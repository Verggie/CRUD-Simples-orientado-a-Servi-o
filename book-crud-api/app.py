from flask import Flask, request, jsonify, abort
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.exc import IntegrityError
from dataclasses import dataclass

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///books.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

@dataclass
class Book(db.Model):
    id: int
    title: str
    author: str
    published_year: int

    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False, unique=False)
    author = db.Column(db.String(120), nullable=False)
    published_year = db.Column(db.Integer, nullable=True)

@app.before_first_request
def create_tables():
    db.create_all()

# Health
@app.route('/health', methods=['GET'])
def health():
    return jsonify({'status': 'ok'})

# Create
@app.route('/books', methods=['POST'])
def create_book():
    data = request.get_json() or {}
    title = data.get('title')
    author = data.get('author')
    year = data.get('published_year')
    if not title or not author:
        return jsonify({'error': 'title and author are required'}), 400
    book = Book(title=title, author=author, published_year=year)
    db.session.add(book)
    try:
        db.session.commit()
    except IntegrityError:
        db.session.rollback()
        return jsonify({'error': 'could not save book'}), 500
    return jsonify(book), 201

# Read (list)
@app.route('/books', methods=['GET'])
def list_books():
    books = Book.query.all()
    return jsonify([b.__dict__ for b in books])

# Read (single)
@app.route('/books/<int:book_id>', methods=['GET'])
def get_book(book_id):
    book = Book.query.get_or_404(book_id)
    return jsonify(book)

# Update
@app.route('/books/<int:book_id>', methods=['PUT', 'PATCH'])
def update_book(book_id):
    book = Book.query.get_or_404(book_id)
    data = request.get_json() or {}
    if 'title' in data:
        book.title = data['title']
    if 'author' in data:
        book.author = data['author']
    if 'published_year' in data:
        book.published_year = data['published_year']
    db.session.commit()
    return jsonify(book)

# Delete
@app.route('/books/<int:book_id>', methods=['DELETE'])
def delete_book(book_id):
    book = Book.query.get_or_404(book_id)
    db.session.delete(book)
    db.session.commit()
    return '', 204

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
