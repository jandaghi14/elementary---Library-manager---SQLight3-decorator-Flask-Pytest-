from flask import Flask , jsonify , request
import database as db
app = Flask(__name__)


@app.route('/lib/')
def welcome():
    return jsonify({"message":"Welcome"})

@app.route('/lib/authors')
def all_authors():
    output = []
    response = db.get_all_author()
    for i in response:
        output.append({
            i[0] :i[1]
            })
    return jsonify(output) , 200

@app.route('/lib/authors/', methods = ['POST'])
def add_author():
    data = request.get_json()
    author_name = data['name']
    response = db.add_author(author_name)
    if response != True:
        return jsonify({"error" : f"The author {author_name} already exists in database!"}) , 404
    return jsonify({"message" : f"The author {author_name} added successfully!"}) , 201

@app.route("/lib/books")
def get_all_books():
    response = db.get_all_books_joined()
    if response == None:
        return jsonify({"error" : "No data in database"}) , 404
    return jsonify(response) , 200
    
@app.route('/lib/books/' , methods = ['POST'])
def add_book():
    data = request.get_json()
    response = db.add_book(data['title'] , data['author_name'])
    if response:
        return jsonify({'message' : f'Book {data['title']} added successfully! '}) , 201
    return jsonify({"error" : "The book could not be added."})

@app.route('/lib/books/<int:book_id>/borrow' , methods = ['POST'])
def borrow(book_id):
    response = db.borrow(book_id)
    if response == True : return jsonify({"message" : "the book is successfully borrowed"}) , 201
    elif  response == False : return jsonify({"unavailable" : "The book was already taken"}), 401
    else: return jsonify({"error" : " The book does not exist in database at all."}), 404
        
@app.route('/lib/books/<int:book_id>/return_book' , methods = ['POST'])
def return_book(book_id):
    response = db.return_book(book_id)
    return jsonify({"message" : "The book is returned and set in database successfully!"}) , 201 


if __name__ == '__main__':
    app.run(debug=True)
    
    
    