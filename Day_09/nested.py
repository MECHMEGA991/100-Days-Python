capitals={
    "France":"Paris",
    "Germany":"Berlin",
}

# Nested List in Dictionaries

# travel_log={
#     "France": ["Paris","London","Lille"],
#     "Germany":["Berlin","Mongo"]
# }
#
# for i in travel_log:
#     print(travel_log[i])
#
# print(travel_log["France"][2]) # Lille

nested_list=['A','B','C',['D','E']]

print(nested_list[3])
print(nested_list[3][0])

print(len(nested_list))

# dictionary in dictionary

travel_log={
    "France": {
        "visit":8,
        "food":"Mango"
    },
    "Germany":{
        "place":["Berlin","Mongo"],
        "visits":5,
    }
}
print(travel_log)
print(travel_log["Germany"]["place"])
print(travel_log["Germany"]["place"][1])