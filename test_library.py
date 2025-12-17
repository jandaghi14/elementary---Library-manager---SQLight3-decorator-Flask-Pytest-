import pytest
import os
os.environ["TEST_DB"] = "test_tasks.db"
from app import app
import database as db
import time
import gc


@pytest.fixture
def client():
    app.config['TESTING'] = True
    if os.path.exists("test_tasks.db"):
        os.remove("test_tasks.db")
    db.create_table()
    with app.test_client() as client:
        yield client
    db.close_all_connections()
    if os.path.exists("test_tasks.db"):
        os.remove("test_tasks.db")
        

def test_add_author(client):
    response = client.post('/lib/authors/' , json = {"name" :"Parvaneh"})
    assert response.status_code == 201
    assert 'message' in response.json
    
def test_add_book_successfully(client):
    response = client.post('/lib/books/' , json = {"title" : "Harry Potter" , "author_name" : "JKRollings"})
    assert response.status_code == 201
    assert 'message' in response.json   

def test_books_show_authors_name(client):
    client.post('/lib/books/' , json = {"title" : "Harry Potter" , "author_name" : "JKRollings"})
    response = client.get("/lib/books")
    # assert response.status_code == 200
    assert response.json[0]["Author"] == "JKRollings"

def test_borrow_available(client):
    client.post('/lib/books/' , json = {"title" : "Harry Potter" , "author_name" : "JKRollings"})
    response = client.post('/lib/books/1/borrow')
    assert response.status_code == 201
    assert 'message' in response.json    
    
def test_borrow_unavailable_book(client):
    client.post('/lib/books/' , json = {"title" : "Harry Potter" , "author_name" : "JKRollings"})
    client.post('/lib/books/1/borrow')
    response = client.post('/lib/books/1/borrow')
    assert "unavailable" in  response.json
    assert response.status_code == 401

def test_return_book(client):
    client.post('/lib/books/' , json = {"title" : "Harry Potter" , "author_name" : "JKRollings"})
    client.post('/lib/books/1/borrow')
    response = client.post('/lib/books/1/return_book')
    assert response.status_code == 201
    assert 'message' in response.json
    
def test_borrow_nonexist_book(client):
    response = client.post('/lib/books/1/borrow')
    assert "error" in  response.json
    assert response.status_code == 404
    