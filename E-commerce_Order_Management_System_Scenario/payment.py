'''
4. Payment Model :
Fields: id, order_id, amount, method (enum: card, paypal, cod), status (enum: success, failed, pending), 
transaction_id (optional) Custom validator for transaction_id format if method is not COD.

'''