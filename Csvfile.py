import pandas as pd
data = {
    "Customer_name":["Akash Yadav" , "Nikhil ","Sachin Kumar Singh" , "Nidhi Yadav" , "Priya"],
    "Customer_address" : ["Jaunpur", "Azamgrah" , "jammu" , "Delhi" , "Jaunpur"],
    "Cusgfghghftomer_age" : [20,23,10 , 18 , 19],
    "customer_gender" : ['M','M','M' , 'F' , 'F']
}
df = pd.DataFrame(data)
df.to_csv("file.csv")