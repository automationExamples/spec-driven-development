# Manual Testing Guide

## Using curl

### Create Transaction

```
curl -X POST http://localhost:8000/transactions \
  -H 'Content-Type: application/json' \
  -d '{"description": "Starbucks coffee", "amount": 4.5, "date": "2023-12-01"}'
```

### List Transactions

```
curl http://localhost:8000/transactions
```

### Filter by Category

```
curl http://localhost:8000/transactions?category=dining
```

### Get Transaction by ID

```
curl http://localhost:8000/transactions/<id>
```

### Delete Transaction

```
curl -X DELETE http://localhost:8000/transactions/<id>
```

### Get Summary

```
curl http://localhost:8000/transactions/summary
```

## Using Postman

Import postman_collection.json for ready-to-use requests.
