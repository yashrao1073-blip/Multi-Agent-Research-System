from graph import graph

result = graph.invoke({
    "question": "Compare major cloud computing providers",
    "sources": [],
    "attempts": 0
})

print(result["report"])
