capitals = {
    "France" : "Paris",
    "Germany" : "Berlin"
}

# Nested list in dictionary

travel_log= {
    "France": ["Paris","Lillie","Dijon"],
    "Germany": ["Stuttgart","Berlin"]
}

print(travel_log["France"][1])

nested_list= [1,2,3,[4,5,6,7]]

print(nested_list[3][2])

travel_book = {
    "India":{
        "number of times visited" : 4,
        "cities visited" : ["Mumbai","Pune","Bangalore","Delhi","Hyderabad"]
    },
    "Canada": {
        "number of times visited" : 2,
        "cities visited": ["Ottawa","Toronto","Vancouver","Nigeria Falls"]
    },

    "USA" : {
        "number of times visited" : 9,
        "cities visited" : ["Connecticut","Seattle","Dallas","Houston","New York","Los Angeles","Chicago"]
    }
}