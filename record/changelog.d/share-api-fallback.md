### Changed

- The read-and-file skill and `scratch/tools/chatgpt_share.py` take a ChatGPT share from the share API (`backend-api/share/<id>`) as JSON when the share page answers HTTP 503 "Details could not be loaded.", as it did for every share fetched from a cloud session on 2026-12-06. The decoder reads the JSON as it reads a page; the skill's step 1 says when and how.
