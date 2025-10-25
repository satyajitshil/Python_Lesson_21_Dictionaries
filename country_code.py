con_code = {"India" : "0091",
            "Japan" : "0081",
            "Nepal" : "00977"}

print("India Phone Line:")
print(con_code.get("India", "Not Found"))

print("Russia Hot Line")
print(con_code.get("Russia", "Not Found"))