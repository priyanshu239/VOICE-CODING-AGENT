def generate_skeleton(command):

    command = command.lower()

    if "vector" in command:
        return "vector<int> v;"

    if "stack" in command:
        return "stack<int> st;"

    if "queue" in command:
        return "queue<int> q;"

    if "graph" in command or "adjacency" in command:
        return "vector<vector<int>> adj(n);"

    if "dp" in command:
        return "vector<int> dp(n);"

    if "binary search"in command:
        return """
int binarySearch(vector<int> &arr, int x) {

    int low = 0;
    int high = arr.size() - 1;

    while (low <= high) {

        int mid = low + (high - low) / 2;
        if (arr[mid] == x)
            return mid;
        if (arr[mid] < x)
            low = mid + 1;

        else
            high = mid - 1;
    }

    return -1;
}
"""

    if "bfs" in command:
        return """
queue<int> q;
vector<bool> vis(n, false);

q.push(start);

while (!q.empty()) {

    int node = q.front();
    q.pop();

}
"""

    if "dfs" in command:
        return """
void dfs(int node) {

    vis[node] = true;

    for (auto it : adj[node]) {

        if (!vis[it]) {
            dfs(it);
        }

    }
}
"""

    return "// skeleton not found"