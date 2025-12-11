================================================================================
MPCS 53001 DATABASES - ASSIGNMENT 6 COMPLETE WALKTHROUGH
Neo4j Desktop (Local Installation)
================================================================================

OVERVIEW
--------
Build a movie database in Neo4j with movies, directors, users, friendships,
and user interactions (likes, dislikes, comments). Then write 6 queries.

================================================================================
STEP 1: SETUP NEO4J DESKTOP
================================================================================

1. Download Neo4j Desktop from https://neo4j.com/download/
2. Install and open Neo4j Desktop
3. Click "New Project" (or use an existing project)
4. Click "Add" → "Local DBMS"
5. Name it: MoviesDB
6. Set a password (remember it)
7. Click "Create"
8. Click "Start" to start the database
9. Once running, click "Open" to launch Neo4j Browser

================================================================================
STEP 2: CREATE CONSTRAINTS (Run these first, one at a time)
================================================================================

CREATE CONSTRAINT MovieConstraint FOR (m:Movie) REQUIRE m.title IS UNIQUE;

CREATE CONSTRAINT UserConstraint FOR (u:User) REQUIRE u.name IS UNIQUE;

CREATE CONSTRAINT DirectorConstraint FOR (u:Director) REQUIRE u.name IS UNIQUE;

================================================================================
STEP 3: LOAD DATA (Run each block separately in Neo4j Browser)
================================================================================

-- 3A: CREATE MOVIES --

CREATE (:Movie {title: 'The Shawshank Redemption', genre: 'Drama', year: 1994}),
       (:Movie {title: 'The Godfather', genre: 'Crime', year: 1972}),
       (:Movie {title: 'The Dark Knight', genre: 'Action', year: 2008}),
       (:Movie {title: 'Pulp Fiction', genre: 'Crime', year: 1994}),
       (:Movie {title: 'Forrest Gump', genre: 'Drama', year: 1994}),
       (:Movie {title: 'Inception', genre: 'Sci-Fi', year: 2010}),
       (:Movie {title: 'The Matrix', genre: 'Sci-Fi', year: 1999}),
       (:Movie {title: 'Interstellar', genre: 'Sci-Fi', year: 2014});

-- 3B: CREATE DIRECTORS --

CREATE (:Director {name: 'Frank Darabont'}),
       (:Director {name: 'Francis Ford Coppola'}),
       (:Director {name: 'Quentin Tarantino'}),
       (:Director {name: 'Robert Zemeckis'}),
       (:Director {name: 'Lana Wachowski'}),
       (:Director {name: 'Lilly Wachowski'}),
       (:Director {name: 'Christopher Nolan'});

-- 3C: CREATE USERS --

CREATE (:User {name: 'Alice'}),
       (:User {name: 'Bob'}),
       (:User {name: 'Charlie'}),
       (:User {name: 'David'}),
       (:User {name: 'Emily'});

-- 3D: CREATE FRIENDSHIPS (run each separately) --

MATCH (a:User {name: 'Alice'}), (b:User {name: 'Bob'})
MERGE (a)-[:FRIEND]->(b);

MATCH (a:User {name: 'Alice'}), (c:User {name: 'Charlie'})
MERGE (a)-[:FRIEND]->(c);

MATCH (b:User {name: 'Bob'}), (d:User {name: 'David'})
MERGE (b)-[:FRIEND]->(d);

MATCH (d:User {name: 'David'}), (e:User {name: 'Emily'})
MERGE (d)-[:FRIEND]->(e);

-- 3E: CREATE DIRECTED RELATIONSHIPS (run each separately) --

MATCH (m:Movie {title: 'The Shawshank Redemption'}), (d:Director {name: 'Frank Darabont'})
MERGE (d)-[:DIRECTED]->(m);

MATCH (m:Movie {title: 'The Godfather'}), (d:Director {name: 'Francis Ford Coppola'})
MERGE (d)-[:DIRECTED]->(m);

MATCH (m:Movie {title: 'The Dark Knight'}), (d:Director {name: 'Christopher Nolan'})
MERGE (d)-[:DIRECTED]->(m);

-- 3F: CREATE LIKE RELATIONSHIPS (run each separately) --

MATCH (u:User {name: 'Alice'}), (m:Movie {title: 'The Shawshank Redemption'})
MERGE (u)-[:LIKE]->(m);

MATCH (u:User {name: 'Bob'}), (m:Movie {title: 'The Godfather'})
MERGE (u)-[:LIKE]->(m);

MATCH (u:User {name: 'Charlie'}), (m:Movie {title: 'The Dark Knight'})
MERGE (u)-[:LIKE]->(m);

-- 3G: CREATE DISLIKE RELATIONSHIPS (run each separately) --

MATCH (u:User {name: 'Alice'}), (m:Movie {title: 'Pulp Fiction'})
MERGE (u)-[:DISLIKE]->(m);

MATCH (u:User {name: 'Bob'}), (m:Movie {title: 'The Shawshank Redemption'})
MERGE (u)-[:DISLIKE]->(m);

-- 3H: CREATE COMMENT RELATIONSHIPS (run each separately) --

MATCH (u:User {name: 'Alice'}), (m:Movie {title: 'The Shawshank Redemption'})
MERGE (u)-[:COMMENT {text: 'One of the best movies ever!'}]->(m);

MATCH (u:User {name: 'Bob'}), (m:Movie {title: 'The Dark Knight'})
MERGE (u)-[:COMMENT {text: 'Epic action scenes!'}]->(m);

-- 3I: VERIFY YOUR GRAPH --

MATCH (n) RETURN n;

(You should see a graph with all nodes and relationships)

================================================================================
STEP 4: TASK 3 QUERIES (Run each, screenshot the result)
================================================================================

For your PDF submission, include both the query and a screenshot for each.

------------------------------------------------------------------------------
QUERY 1: Users who disliked 'Pulp Fiction'
------------------------------------------------------------------------------

MATCH (u:User)-[:DISLIKE]->(m:Movie {title: 'Pulp Fiction'})
RETURN u.name AS User;

EXPECTED RESULT: Alice

------------------------------------------------------------------------------
QUERY 2: Action movies directed by Christopher Nolan
------------------------------------------------------------------------------

MATCH (d:Director {name: 'Christopher Nolan'})-[:DIRECTED]->(m:Movie {genre: 'Action'})
RETURN m.title AS Movie;

EXPECTED RESULT: The Dark Knight

------------------------------------------------------------------------------
QUERY 3: Comments on 'The Dark Knight' with commenter names
------------------------------------------------------------------------------

MATCH (u:User)-[c:COMMENT]->(m:Movie {title: 'The Dark Knight'})
RETURN u.name AS Commenter, c.text AS Comment;

EXPECTED RESULT: Bob, "Epic action scenes!"

------------------------------------------------------------------------------
QUERY 4: Users who LIKED and COMMENTED on 'The Shawshank Redemption'
------------------------------------------------------------------------------

MATCH (u:User)-[:LIKE]->(m:Movie {title: 'The Shawshank Redemption'}),
      (u)-[:COMMENT]->(m)
RETURN u.name AS User;

EXPECTED RESULT: Alice

------------------------------------------------------------------------------
QUERY 5: Users who LIKED but did NOT comment on 'The Shawshank Redemption'
------------------------------------------------------------------------------

MATCH (u:User)-[:LIKE]->(m:Movie {title: 'The Shawshank Redemption'})
WHERE NOT (u)-[:COMMENT]->(m)
RETURN u.name AS User;

EXPECTED RESULT: (empty - no rows returned)
(Alice is the only one who liked it, but she also commented)

------------------------------------------------------------------------------
QUERY 6: Movies liked by Alice's friends (for recommendations)
------------------------------------------------------------------------------

MATCH (alice:User {name: 'Alice'})-[:FRIEND]->(friend:User)-[:LIKE]->(m:Movie)
RETURN m.title AS RecommendedMovie;

EXPECTED RESULT: The Godfather (Bob), The Dark Knight (Charlie)

================================================================================
STEP 5: CREATE YOUR SUBMISSION PDF
================================================================================

PAGE 1:
  - Your name

PAGES 2+:
  - For each of the 6 queries:
    1. Copy/paste the Cypher query text
    2. Screenshot of the Neo4j Browser output

================================================================================
TROUBLESHOOTING COMMANDS
================================================================================

-- DELETE ALL DATA AND START OVER --
MATCH (n) DETACH DELETE n;

-- DROP CONSTRAINTS --
DROP CONSTRAINT MovieConstraint;
DROP CONSTRAINT UserConstraint;
DROP CONSTRAINT DirectorConstraint;

-- VIEW ALL CONSTRAINTS --
SHOW CONSTRAINTS;

-- VIEW ALL NODES --
MATCH (n) RETURN n;

-- COUNT NODES BY TYPE --
MATCH (n) RETURN labels(n) AS Type, count(n) AS Count;

================================================================================
DATA REFERENCE
================================================================================

NODES:
  Movies (8):    Shawshank, Godfather, Dark Knight, Pulp Fiction,
                 Forrest Gump, Inception, Matrix, Interstellar
  Directors (7): Darabont, Coppola, Tarantino, Zemeckis,
                 Lana Wachowski, Lilly Wachowski, Nolan
  Users (5):     Alice, Bob, Charlie, David, Emily

RELATIONSHIPS:
  FRIEND:    Alice->Bob, Alice->Charlie, Bob->David, David->Emily
  DIRECTED:  Darabont->Shawshank, Coppola->Godfather, Nolan->Dark Knight
  LIKE:      Alice->Shawshank, Bob->Godfather, Charlie->Dark Knight
  DISLIKE:   Alice->Pulp Fiction, Bob->Shawshank
  COMMENT:   Alice->Shawshank ("One of the best movies ever!")
             Bob->Dark Knight ("Epic action scenes!")

================================================================================