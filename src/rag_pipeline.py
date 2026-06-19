import os

def retrieve_document(query):
    data_folder = "data"
    query = query.lower()

    for file in os.listdir(data_folder):
        path = os.path.join(data_folder, file)

        with open(path, "r", encoding="utf-8") as f:
            content = f.read()

        if (
            query in file.lower()
            or any(word in file.lower() for word in query.split())
            or any(word in content.lower() for word in query.split())
        ):
            return {
                "source": file,
                "content": content
            }

    return None


question = input("Ask Question: ")

result = retrieve_document(question)

if result:
    print("\nSource:", result["source"])
    print("\nContent:\n")
    print(result["content"])
else:
    print("No document found")