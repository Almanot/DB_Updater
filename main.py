import Importer
import unConverter
from dotenv import load_dotenv
import os

load_dotenv()

feedLink = os.getenv("feed_url");
encodedFilePath = os.getenv("encoded_db_file");
decodedFilePath = os.getenv("decoded_db_file");
oldFilePath = os.getenv("outdated_db_file");

#Download fresh feed
Importer.GetDBtoFile(feedLink, savePath=encodedFilePath);

#Convert unicode escaped characters to normal text and save to file
unConverter.decode_html_in_file(encodedFilePath, decodedFilePath);