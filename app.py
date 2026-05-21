from flask import Flask,render_template,request
import csv
import matplotlib.pyplot as plt

app=Flask(__name__)


@app.route("/")
def home():
    return render_template(
        "index.html",
        search_type=request.args.get('searchType'),
        search_query=request.args.get('movieinput')
        
    )


def mov_data():
    movies=[]
    
    with open("movie_dataset_50_rows.csv", "r") as f:
        reader = csv.DictReader(f)
        
        for row in reader:
            movies.append(row)
    
    if len(movies)==0:
        return render_template(
            "error.html",
            message="No Movies Found"
        )
    return movies    
        
        
@app.route("/movies")
def all_data():
    movies= mov_data()
    return render_template(
        "movies.html",
        data=movies
    )  

#-------------Movie ID and movie name------------#
@app.route("/search")
def search_ID():
    search_type=request.args.get('searchType')
    movie_id =request.args.get("movieinput")
    movie_name=request.args.get("movieinput")
    data = mov_data()
    for row in data:
        if movie_id==row["Movie ID"] and search_type=="id":
            return render_template(
                "movie.html",
                row=row
            )
        if movie_name==row["Title"] and search_type=="name":
            return render_template(
                "movie.html",
                row=row
            )    
        
    return render_template(
        "error.html",
        message="No movie found"
            )    




    



        
    
    
    
if __name__=="__main__":
    app.run(debug=True)          
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
                
            