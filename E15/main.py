import requests
RequirementsFilePath = "E15/reqs.txt"
orignalFilePath = "E15/original.txt"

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

def logOriginal(requirementsList):
    with open(orignalFilePath, "w") as originalFile:
        for i in range(len(requirementsList)):
            originalFile.write(f"{requirementsList[i]} : {packageExists(requirementsList[i])}\n")


reqs = readFile(RequirementsFilePath)
logOriginal(reqs)
