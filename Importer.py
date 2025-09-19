import requests

def GetDBtoFile(url, savePath, params=None):
    """
    downloads a database feed from a given URL and saves it to a specified file path.
    """

    response = requests.get(url, params=params);
    
    with open(savePath, "wb") as file:
        file.write(response.content);