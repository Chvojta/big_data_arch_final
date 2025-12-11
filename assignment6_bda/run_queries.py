#!/usr/bin/env python3
import subprocess

def run(query):
    result = subprocess.run(
        ["cypher-shell", "-u", "neo4j", "-p", "password", query],
        capture_output=True, text=True
    )
    return result.stdout.strip() if result.stdout.strip() else "(no rows)"

# Task 1: Initialize database (clear existing data)
print("=== TASK 1: Initialize Database ===")
print()
c1 = "MATCH (n) DETACH DELETE n;"
print(c1)
print(run(c1))
print()

# Task 2: Create constraints and insert data
print("=== TASK 2: Create Constraints and Insert Data ===")
print()

print("-- Create Constraints --")
print()

c2 = "DROP CONSTRAINT MovieConstraint IF EXISTS;"
print(c2)
print(run(c2))
print()

c3 = "DROP CONSTRAINT UserConstraint IF EXISTS;"
print(c3)
print(run(c3))
print()

c4 = "DROP CONSTRAINT DirectorConstraint IF EXISTS;"
print(c4)
print(run(c4))
print()

c5 = "CREATE CONSTRAINT MovieConstraint FOR (m:Movie) REQUIRE m.title IS UNIQUE;"
print(c5)
print(run(c5))
print()

c6 = "CREATE CONSTRAINT UserConstraint FOR (u:User) REQUIRE u.name IS UNIQUE;"
print(c6)
print(run(c6))
print()

c7 = "CREATE CONSTRAINT DirectorConstraint FOR (d:Director) REQUIRE d.name IS UNIQUE;"
print(c7)
print(run(c7))
print()

print("-- Insert Movies --")
print()
c8 = """CREATE (:Movie {title: 'The Shawshank Redemption', genre: 'Drama', year: 1994}),
       (:Movie {title: 'The Godfather', genre: 'Crime', year: 1972}),
       (:Movie {title: 'The Dark Knight', genre: 'Action', year: 2008}),
       (:Movie {title: 'Pulp Fiction', genre: 'Crime', year: 1994}),
       (:Movie {title: 'Forrest Gump', genre: 'Drama', year: 1994}),
       (:Movie {title: 'Inception', genre: 'Sci-Fi', year: 2010}),
       (:Movie {title: 'The Matrix', genre: 'Sci-Fi', year: 1999}),
       (:Movie {title: 'Interstellar', genre: 'Sci-Fi', year: 2014});"""
print(c8)
print(run(c8))
print()

print("-- Insert Directors --")
print()
c9 = """CREATE (:Director {name: 'Frank Darabont'}),
       (:Director {name: 'Francis Ford Coppola'}),
       (:Director {name: 'Quentin Tarantino'}),
       (:Director {name: 'Robert Zemeckis'}),
       (:Director {name: 'Lana Wachowski'}),
       (:Director {name: 'Lilly Wachowski'}),
       (:Director {name: 'Christopher Nolan'});"""
print(c9)
print(run(c9))
print()

print("-- Insert Users --")
print()
c10 = """CREATE (:User {name: 'Alice'}),
       (:User {name: 'Bob'}),
       (:User {name: 'Charlie'}),
       (:User {name: 'David'}),
       (:User {name: 'Emily'});"""
print(c10)
print(run(c10))
print()

print("-- Create FRIEND Relationships --")
print()
c11 = "MATCH (a:User {name: 'Alice'}), (b:User {name: 'Bob'}) MERGE (a)-[:FRIEND]->(b);"
print(c11)
print(run(c11))
print()

c12 = "MATCH (a:User {name: 'Alice'}), (c:User {name: 'Charlie'}) MERGE (a)-[:FRIEND]->(c);"
print(c12)
print(run(c12))
print()

c13 = "MATCH (b:User {name: 'Bob'}), (d:User {name: 'David'}) MERGE (b)-[:FRIEND]->(d);"
print(c13)
print(run(c13))
print()

c14 = "MATCH (d:User {name: 'David'}), (e:User {name: 'Emily'}) MERGE (d)-[:FRIEND]->(e);"
print(c14)
print(run(c14))
print()

print("-- Create DIRECTED Relationships --")
print()
c15 = "MATCH (m:Movie {title: 'The Shawshank Redemption'}), (d:Director {name: 'Frank Darabont'}) MERGE (d)-[:DIRECTED]->(m);"
print(c15)
print(run(c15))
print()

c16 = "MATCH (m:Movie {title: 'The Godfather'}), (d:Director {name: 'Francis Ford Coppola'}) MERGE (d)-[:DIRECTED]->(m);"
print(c16)
print(run(c16))
print()

c17 = "MATCH (m:Movie {title: 'The Dark Knight'}), (d:Director {name: 'Christopher Nolan'}) MERGE (d)-[:DIRECTED]->(m);"
print(c17)
print(run(c17))
print()

print("-- Create LIKE Relationships --")
print()
c18 = "MATCH (u:User {name: 'Alice'}), (m:Movie {title: 'The Shawshank Redemption'}) MERGE (u)-[:LIKE]->(m);"
print(c18)
print(run(c18))
print()

c19 = "MATCH (u:User {name: 'Bob'}), (m:Movie {title: 'The Godfather'}) MERGE (u)-[:LIKE]->(m);"
print(c19)
print(run(c19))
print()

c20 = "MATCH (u:User {name: 'Charlie'}), (m:Movie {title: 'The Dark Knight'}) MERGE (u)-[:LIKE]->(m);"
print(c20)
print(run(c20))
print()

print("-- Create DISLIKE Relationships --")
print()
c21 = "MATCH (u:User {name: 'Alice'}), (m:Movie {title: 'Pulp Fiction'}) MERGE (u)-[:DISLIKE]->(m);"
print(c21)
print(run(c21))
print()

c22 = "MATCH (u:User {name: 'Bob'}), (m:Movie {title: 'The Shawshank Redemption'}) MERGE (u)-[:DISLIKE]->(m);"
print(c22)
print(run(c22))
print()

print("-- Create COMMENT Relationships --")
print()
c23 = "MATCH (u:User {name: 'Alice'}), (m:Movie {title: 'The Shawshank Redemption'}) MERGE (u)-[:COMMENT {text: 'One of the best movies ever!'}]->(m);"
print(c23)
print(run(c23))
print()

c24 = "MATCH (u:User {name: 'Bob'}), (m:Movie {title: 'The Dark Knight'}) MERGE (u)-[:COMMENT {text: 'Epic action scenes!'}]->(m);"
print(c24)
print(run(c24))
print()

print("-- Verify Data --")
print()
c25 = "MATCH (n) RETURN labels(n) AS Type, count(n) AS Count;"
print(c25)
print(run(c25))
print()

# Task 3: Queries
print("=== TASK 3: Queries ===")
print()

q1 = "MATCH (u:User)-[:DISLIKE]->(m:Movie {title: 'Pulp Fiction'}) RETURN u.name AS User;"
print("Query 1:", q1)
print(run(q1))
print()

q2 = "MATCH (d:Director {name: 'Christopher Nolan'})-[:DIRECTED]->(m:Movie {genre: 'Action'}) RETURN m.title AS Movie;"
print("Query 2:", q2)
print(run(q2))
print()

q3 = "MATCH (u:User)-[c:COMMENT]->(m:Movie {title: 'The Dark Knight'}) RETURN u.name AS Commenter, c.text AS Comment;"
print("Query 3:", q3)
print(run(q3))
print()

q4 = "MATCH (u:User)-[:LIKE]->(m:Movie {title: 'The Shawshank Redemption'}), (u)-[:COMMENT]->(m) RETURN u.name AS User;"
print("Query 4:", q4)
print(run(q4))
print()

q5 = "MATCH (u:User)-[:LIKE]->(m:Movie {title: 'The Shawshank Redemption'}) WHERE NOT (u)-[:COMMENT]->(m) RETURN u.name AS User;"
print("Query 5:", q5)
print(run(q5))
print()

q6 = "MATCH (alice:User {name: 'Alice'})-[:FRIEND]->(friend:User)-[:LIKE]->(m:Movie) RETURN m.title AS RecommendedMovie;"
print("Query 6:", q6)
print(run(q6))
