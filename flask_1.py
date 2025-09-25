from flask import Flask, request, jsonify

app = Flask(__name__)

books = [
    {"id": 1, "title": "Concept of Physics", "author": "H.C Verma"},
    {"id": 2, "title": "Gunahon ka Devta", "author": "Dharamvir Bharti"},
    {"id": 3, "title": "Problems in General Physsics", "author": "I.E Irodov"},
    {"id": 4, "title": "Physsics", "author": "I.E"}
]
@app.route('/books' , methods=['GET'])
def get_books():
    return jsonify(books)

@app.route('/books/<int:book_id>' , methods=['GET'])
def get_book(book_id):
    book = next((book for book in books if book["id"] == book_id), None)
    return jsonify(book) if book else (jsonify({"error": "Book not found"}), 404)

@app.route('/books', methods=['POST'])
def add_book():
    new_book = request.get_json()
    books.append(new_book)
    print("-------------------------", books)

    return jsonify(new_book), 201

print("-------------------------" , books)

@app.route('/books/<int:book_id>' , methods=['PUT'])
def update_book(book_id):
  book = next((book  for book in books if book["id"] == book_id), None)
  if not book:
      return jsonify({"error" : "Book not found"}) , 404
  updated_data = request.json
  book.update(updated_data)
  return jsonify(book)

@app.route('/books/<int:book_id>' , methods =['DELETE'])
def delete_book(book_id):
    book = next((book for book in books if book["id"] == book_id), None)
    if not book:
        return jsonify({"error": "Book not found"}), 404
    books.remove(book)
    print("--------",books)

    return jsonify({"msg": "Book has been deleted"}) ,201
# if __name__ == '__main__':
#     app.run(debug=True)