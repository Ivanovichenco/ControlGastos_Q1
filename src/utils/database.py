import os
from supabase import create_client, Client
from typing import List, Dict, Optional
import logging

# Supabase client instance
supabase_client: Optional[Client] = None

def init_supabase(url: str, key: str) -> Client:
    """
    Initialize Supabase client
    """
    global supabase_client
    try:
        supabase_client = create_client(url, key)
        logging.info("Supabase client initialized successfully")
        return supabase_client
    except Exception as e:
        logging.error(f"Error initializing Supabase client: {e}")
        raise e

def get_supabase_client() -> Client:
    """
    Get the Supabase client instance
    """
    global supabase_client
    if supabase_client is None:
        raise Exception("Supabase client not initialized. Call init_supabase first.")
    return supabase_client

def get_transactions() -> List[Dict]:
    """
    Get all transactions from the database
    """
    try:
        client = get_supabase_client()
        response = client.table('transactions').select('*').order('created_at', desc=True).execute()
        return response.data
    except Exception as e:
        logging.error(f"Error fetching transactions: {e}")
        raise e

def add_transaction(description: str, amount: float, type: str, category: str, transaction_date: str = None) -> Dict:
    """
    Add a new transaction to the database
    """
    client = get_supabase_client()
    transaction_data = {
        'description': description,
        'amount': amount,
        'type': type,
        'category': category
    }
    
    # If transaction_date is provided, include it in the data
    if transaction_date:
        transaction_data['transaction_date'] = transaction_date
    
    try:
        # Try to insert the transaction with the date
        response = client.table('transactions').insert(transaction_data).execute()
        logging.info(f"Added transaction: {response.data[0]}")
        return response.data[0]
    except Exception as e:
        # If it fails because the transaction_date column doesn't exist, try without it
        if "transaction_date" in str(e).lower() or "column" in str(e).lower():
            # Remove transaction_date from the data and try again
            if 'transaction_date' in transaction_data:
                del transaction_data['transaction_date']
            try:
                response = client.table('transactions').insert(transaction_data).execute()
                logging.info(f"Added transaction without transaction_date: {response.data[0]}")
                return response.data[0]
            except Exception as e2:
                logging.error(f"Error adding transaction without transaction_date: {e2}")
                raise e2
        else:
            logging.error(f"Error adding transaction: {e}")
            raise e

def delete_transaction(transaction_id: str) -> bool:
    """
    Delete a transaction by ID
    """
    try:
        client = get_supabase_client()
        response = client.table('transactions').delete().eq('id', transaction_id).execute()
        if response.data:
            logging.info(f"Deleted transaction with ID: {transaction_id}")
            return True
        else:
            logging.warning(f"No transaction found with ID: {transaction_id}")
            return False
    except Exception as e:
        logging.error(f"Error deleting transaction: {e}")
        raise e

def get_transaction_stats() -> Dict:
    """
    Get transaction statistics (total income, total expenses, balance)
    """
    try:
        client = get_supabase_client()
        # Get all transactions
        transactions = get_transactions()
        
        total_income = sum(t['amount'] for t in transactions if t['type'] == 'income')
        total_expenses = sum(t['amount'] for t in transactions if t['type'] == 'expense')
        balance = total_income - total_expenses
        
        return {
            'total_income': total_income,
            'total_expenses': total_expenses,
            'balance': balance
        }
    except Exception as e:
        logging.error(f"Error getting transaction stats: {e}")
        raise e