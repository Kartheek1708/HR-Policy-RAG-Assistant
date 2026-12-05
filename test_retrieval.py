from rag_pipeline import retriever

queries = [
    "Sick Leave SL annual entitlement",
    "Sick Leave days per year",
    "Sick Leave entitlement employees"
]

for query in queries:
    print("\nQUERY:", query)

    docs = retriever.invoke(query)

    for i, doc in enumerate(docs, 1):
        if "Sick Leave" in doc.page_content or "sick leave" in doc.page_content:
            print("RANK:", i)
            print("CONTENT:\n", doc.page_content)