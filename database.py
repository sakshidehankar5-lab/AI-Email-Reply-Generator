"""
Database module for storing and retrieving email replies
Uses SQLite for persistent storage
"""

import sqlite3
from datetime import datetime
import os


DB_PATH = 'email_replies.db'


def get_connection():
    """Create and return a database connection"""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row  # Enable column access by name
    return conn


def init_db():
    """Initialize the database with required tables"""
    conn = get_connection()
    cursor = conn.cursor()
    
    # Create replies table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS replies (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            original_email TEXT NOT NULL,
            tone TEXT NOT NULL,
            length TEXT NOT NULL,
            generated_reply TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    conn.commit()
    conn.close()


def save_reply(original_email: str, tone: str, length: str, generated_reply: str):
    """
    Save a generated reply to the database
    
    Args:
        original_email: The original email text
        tone: The tone used for generation
        length: The length used for generation
        generated_reply: The AI-generated reply
    """
    conn = get_connection()
    cursor = conn.cursor()
    
    cursor.execute('''
        INSERT INTO replies (original_email, tone, length, generated_reply)
        VALUES (?, ?, ?, ?)
    ''', (original_email, tone, length, generated_reply))
    
    conn.commit()
    conn.close()


def get_reply_history(limit: int = 50):
    """
    Retrieve reply history from the database
    
    Args:
        limit: Maximum number of replies to retrieve
    
    Returns:
        List of dictionaries containing reply data
    """
    conn = get_connection()
    cursor = conn.cursor()
    
    cursor.execute('''
        SELECT id, original_email, tone, length, generated_reply, created_at
        FROM replies
        ORDER BY created_at DESC
        LIMIT ?
    ''', (limit,))
    
    rows = cursor.fetchall()
    conn.close()
    
    # Convert rows to list of dictionaries
    replies = []
    for row in rows:
        replies.append({
            'id': row['id'],
            'original_email': row['original_email'],
            'tone': row['tone'],
            'length': row['length'],
            'generated_reply': row['generated_reply'],
            'created_at': row['created_at']
        })
    
    return replies
