import pandas as pd
import networkx as nx

# build the graph
g = nx.Graph()

# read files
df_nodes = pd.read_csv("nodes.csv")
df_edges = pd.read_csv("edges.csv")

# add nodes
for node_id, name in zip(df_nodes["spotify_id"], df_nodes["name"]):
    g.add_node(node_id,name=name)

# add edges
for _, row in df_edges.iterrows():
    g.add_edge(row["id_0"], row["id_1"])

# check that the nodes and edges exist - passed
print(len(g.nodes))
print(len(g.edges))

########## CENTRALITY DEGREE ###########

# calculate degree of centrality for every node in the graph (g)
# returns dictionary of node_id: degree of centrality
centrality_degree = nx.degree_centrality(g)

# sort by the second element (degree of centrality) from lowest to highest
sorted_centrality = sorted(centrality_degree.items(), key=lambda x: x[1])

# get the last 50 elements (top 50 highest degree of centralities)
top_50 = sorted_centrality[-50:]

# loop through each node id, degree pair
for id, degree in top_50:
    # use the node id to get the name from g.nodes
    node_name = g.nodes[id]["name"]
    print(id, node_name, degree)


########## NEIGHBORS ###########
node_followers = {}
# sets the index to spotify_id and filters by followers for quick lookup
followers_dict = df_nodes.set_index("spotify_id")["followers"].to_dict()

for node in g.nodes:
    # get followers of each node. if follower count can't be returned, return 0 to avoid errors
    total_followers = followers_dict.get(node, 0)

    # go through each neighbor of each node
    for neighbor in g.neighbors(node):
        total_followers += followers_dict.get(neighbor,0)
    
    node_followers[node] = total_followers

sorted_importance = sorted(node_followers.items(), key=lambda x: x[1])

top_30 = sorted_importance[-30:]

for id, followers in top_30:
    # use the node id to get the name from g.nodes
    node_name = g.nodes[id]["name"]
    print(id, node_name, followers)


