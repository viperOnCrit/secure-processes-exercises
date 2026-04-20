import requests
import re
RequirementsFilePath = "E15/reqs.txt"
orignalFilePath = "E15/original.txt"
halucinateFilePath = "E15/fakeReqs.txt"
halcinatedOuputPath = "E15/hallucinated.txt"

def readFile(filePath):
    outputLines = []
    with open(filePath, 'r') as file:
        for line in file:
            outputLines.append(line.strip())
    return outputLines

def packageExists(package_name: str) -> bool:
    url = f"https://pypi.org/pypi/{package_name}/json"
    response = requests.get(url)
    return response.status_code == 200

def logPackages(requirementsList,filePath):
    with open(filePath, "w") as originalFile:
        for i in range(len(requirementsList)):
            originalFile.write(f"{requirementsList[i]} : {packageExists(requirementsList[i])}\n")

    # TODO: make this based of the reqs.txt, just scramble it somehow

def halucinatePackages(inputArray):
    # swap the first and last letters of each package
    swapedPackages = []

    for package in inputArray:
        swapedPackages.append(package[-1:] + package[1:-1] + package[:1])
    with open(halucinateFilePath, "w") as reqsFile:
        for i in range(len(swapedPackages)):
            reqsFile.write(f"{swapedPackages[i]}\n")

def normalizePackageName(name):
    return re.sub(r"[-_.]+", "-", name).lower()

def levenshteinDistance(source, target):
    if source == target:
        return 0
    if len(source) == 0:
        return len(target)
    if len(target) == 0:
        return len(source)

    previous = list(range(len(target) + 1))
    for i, sourceChar in enumerate(source, start=1):
        current = [i]
        for j, targetChar in enumerate(target, start=1):
            insertCost = current[j - 1] + 1
            deleteCost = previous[j] + 1
            replaceCost = previous[j - 1] + (sourceChar != targetChar)
            current.append(min(insertCost, deleteCost, replaceCost))
        previous = current
    return previous[-1]

def compareReqs(inputFile, base):
    comparingList = readFile(inputFile)
    baseList = readFile(base)
    detectedChanges = []
    removedPackages = []
    exactMatches = []
    hasAnyChange = False

    normalizedBaseMap = {}
    for package in baseList:
        normalizedBaseMap[normalizePackageName(package)] = package

    normalizedComparedSet = set()

    for candidate in comparingList:
        normalizedCandidate = normalizePackageName(candidate)
        normalizedComparedSet.add(normalizedCandidate)

        if normalizedCandidate in normalizedBaseMap:
            exactMatches.append((candidate, normalizedBaseMap[normalizedCandidate]))
            continue

        closestMatch = None
        closestDistance = None

        for package in baseList:
            normalizedPackage = normalizePackageName(package)
            distance = levenshteinDistance(normalizedCandidate, normalizedPackage)

            if closestDistance is None or distance < closestDistance:
                closestDistance = distance
                closestMatch = package

        if closestMatch is None:
            continue

        normalizedClosest = normalizePackageName(closestMatch)
        maxDistance = max(1, len(normalizedClosest) // 3)
        if normalizedCandidate != normalizedClosest and closestDistance <= maxDistance:
            detectedChanges.append((candidate, closestMatch, closestDistance))
        else:
            detectedChanges.append((candidate, None, None))

    for package in baseList:
        if normalizePackageName(package) not in normalizedComparedSet:
            removedPackages.append(package)

    if len(detectedChanges) > 0 or len(removedPackages) > 0:
        hasAnyChange = True

    return {
        "has_changes": hasAnyChange,
        "renamed_or_unmatched": detectedChanges,
        "removed": removedPackages,
        "unchanged": exactMatches
    }
    




reqs = readFile(RequirementsFilePath)
logPackages(reqs,orignalFilePath)
halucinatePackages(reqs)

Fakereqs= readFile(halucinateFilePath)
logPackages(Fakereqs, halcinatedOuputPath)

changes = compareReqs(halucinateFilePath, RequirementsFilePath)
print(f"Requirements changed: {changes['has_changes']}")

for changedName, originalName, distance in changes["renamed_or_unmatched"]:
    if originalName is None:
        print(f"{changedName} -> no close original package match")
    else:
        print(f"{changedName} -> {originalName} (distance={distance})")

for removedPackage in changes["removed"]:
    print(f"Missing from changed requirements: {removedPackage}")
