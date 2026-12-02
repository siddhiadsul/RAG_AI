#how to use this RAG AI Teaching assistance on your own data

## step 1 - collect your videos
move all your video files to the videos folder

## step 2 - convert to mp3
convert all the video files to mp3 by running video_to_mp3

## step 3 - convert mp3 to json
convert all the mp3 files to json by running mp3_to_json

## step 4 - convert the json files to vectors
use the files preprocess_json to convert the json file to a dataframe with embeddings and save it at a joblib file

## step 5 - prompt generation and feeding to LLM

Read the joblib file and load it into the memory. then create a relevant promt as per the user query and feed it to the LLM