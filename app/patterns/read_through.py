"""
Read Through Pattern

In this pattern, cache itself fetches the data from the database
automatically on a cache miss and stores it for future requests.

The cache behaves like a proxy in front of the DB
The app doesn't contain DB logic for reads

Redis does NOT natively support read-through.
There is no built-in mechanism in Redis that can:
- detect misses
- automatically fetch from DB

Real-world “true” read-through is seen in:
- Hazelcast
- Ehcache
- Guava LoadingCache
- AWS DynamoDB DAX

With Redis, you emulate it using:
- A wrapper
- Or a service layer
"""