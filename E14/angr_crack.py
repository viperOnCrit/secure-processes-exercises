#!/usr/bin/env python3
"""
angr_crack.py — symbolic execution password finder
Tuned for: E14/comp5700 (aarch64 PIE ELF)

Usage: python3 angr_crack.py
"""

import angr
import claripy

BINARY      = "E14/comp5700"
MAX_LEN     = 64
SUCCESS_STR = b"You have sucessfully"   # typo is in the original binary
FAILURE_STR = b"Access Denied"


# ── Step 1: load project ────────────────────────────────────────────────────
print(f"[*] Loading {BINARY} ...")
project = angr.Project(BINARY, auto_load_libs=False)
print(f"[*] Arch      : {project.arch.name}")
print(f"[*] Load base : {hex(project.loader.main_object.min_addr)}")


# ── Step 2: find string addresses then use CFG xrefs ───────────────────────
print("[*] Building CFG (this may take a moment) ...")
cfg = project.analyses.CFGFast(normalize=True, collect_data_references=True)

def find_string_addr(needle: bytes) -> int | None:
    base = project.loader.main_object.min_addr
    size = project.loader.main_object.max_addr - base
    data = project.loader.memory.load(base, size)
    offset = data.find(needle)
    if offset == -1:
        return None
    return base + offset

def find_ref_addr(needle: bytes) -> int | None:
    """Find the basic block that references the string, via CFG xrefs."""
    str_addr = find_string_addr(needle)
    if str_addr is None:
        return None
    print(f"    string '{needle[:25].decode()}' @ {hex(str_addr)}")

    # Try xrefs from CFG data references
    for ref in cfg.kb.xrefs.get_xrefs_by_dst(str_addr):
        print(f"    xref found @ {hex(ref.ins_addr)}")
        return ref.ins_addr

    # Fallback: scan every block for adrp/add pairs that resolve to str_addr
    # aarch64 uses adrp (page) + add (offset) to load addresses
    page  = str_addr & ~0xFFF       # 4K page containing the string
    low12 = str_addr & 0xFFF        # offset within that page

    for node in cfg.graph.nodes():
        try:
            block = project.factory.block(node.addr)
            insns = block.capstone.insns
            for i, insn in enumerate(insns):
                # look for adrp that loads the right page
                if insn.mnemonic == "adrp":
                    ops = insn.op_str.split(",")
                    if len(ops) == 2:
                        try:
                            target_page = int(ops[1].strip(), 16)
                            if target_page == page:
                                # check next instruction is add with correct offset
                                if i + 1 < len(insns):
                                    next_insn = insns[i + 1]
                                    if next_insn.mnemonic == "add" and hex(low12) in next_insn.op_str:
                                        print(f"    adrp/add pair  @ {hex(insn.address)}")
                                        return insn.address
                                # return the adrp even without confirming add
                                print(f"    adrp           @ {hex(insn.address)}")
                                return insn.address
                        except ValueError:
                            continue
        except Exception:
            continue
    return None

print("[*] Searching for success instruction ...")
find_addr = find_ref_addr(SUCCESS_STR)

print("[*] Searching for failure instruction ...")
avoid_addr = find_ref_addr(FAILURE_STR)

if find_addr is None:
    print("[!] Could not auto-locate success address.")
    raise SystemExit(1)

print(f"\n[*] FIND_ADDR  = {hex(find_addr)}")
print(f"[*] AVOID_ADDR = {hex(avoid_addr) if avoid_addr else 'None'}\n")


# ── Step 3: symbolic execution over password lengths ───────────────────────
def crack() -> bytes | None:
    for length in range(1, MAX_LEN + 1):
        print(f"    trying length = {length} ...", end="\r", flush=True)

        sym_input = claripy.BVS("password", length * 8)

        state = project.factory.full_init_state(
            stdin=angr.SimFile(
                name="stdin",
                content=sym_input,
                size=length,
            ),
            add_options={
                angr.options.SYMBOL_FILL_UNCONSTRAINED_MEMORY,
                angr.options.SYMBOL_FILL_UNCONSTRAINED_REGISTERS,
            },
        )

        # constrain to printable ASCII
        for byte in sym_input.chop(8):
            state.solver.add(byte >= 0x20)
            state.solver.add(byte <= 0x7e)

        simgr = project.factory.simgr(state)

        explore_kwargs = {"find": find_addr}
        if avoid_addr:
            explore_kwargs["avoid"] = avoid_addr

        simgr.explore(**explore_kwargs)

        if simgr.found:
            found_state = simgr.found[0]
            return found_state.solver.eval(sym_input, cast_to=bytes)

    return None


print("[*] Starting symbolic execution ...\n")
result = crack()

if result:
    print(f"\n[+] Password found!")
    print(f"    Raw   : {result}")
    try:
        print(f"    String: {result.decode()}")
    except UnicodeDecodeError:
        print(f"    Hex   : {result.hex()}")
else:
    print("\n[-] No solution found within length range.")
