ALGORITHMS = [
    {
        "slug": "linear-search",
        "title": "Linear Search",
        "category": "Searching",
        "summary": "Checks each element until the target is found.",
        "description": "Linear Search scans the array from start to end. It works on unsorted data but becomes slow for large inputs.",
        "use_cases": "Small arrays\nUnsorted data\nFirst match lookup",
        "pros_cons": "Pros: Very simple, no preprocessing.\nCons: O(n) time.",
        "cpp_code": """int linearSearch(const vector<int>& a, int target) {
    for (int i = 0; i < (int)a.size(); ++i) {
        if (a[i] == target) return i;
    }
    return -1;
}""",
        "image_key": "search",
    },
    {
        "slug": "binary-search",
        "title": "Binary Search",
        "category": "Searching",
        "summary": "Finds a target in a sorted array by halving the range.",
        "description": "Binary Search repeatedly compares the middle element to the target. It requires sorted input and runs in logarithmic time.",
        "use_cases": "Sorted arrays\nLookup tables\nIndex-based searches",
        "pros_cons": "Pros: O(log n) time.\nCons: Needs sorted data.",
        "cpp_code": """int binarySearch(const vector<int>& a, int target) {
    int l = 0, r = (int)a.size() - 1;
    while (l <= r) {
        int m = l + (r - l) / 2;
        if (a[m] == target) return m;
        if (a[m] < target) l = m + 1;
        else r = m - 1;
    }
    return -1;
}""",
        "image_key": "search",
    },
    {
        "slug": "merge-sort",
        "title": "Merge Sort",
        "category": "Sorting",
        "summary": "Divide-and-conquer sorting with stable output.",
        "description": "Merge Sort splits the array, sorts both halves, and merges them. It guarantees O(n log n) time.",
        "use_cases": "Stable sorting\nLarge datasets\nExternal sorting",
        "pros_cons": "Pros: Stable, predictable time.\nCons: Extra memory usage.",
        "cpp_code": """void mergeVec(vector<int>& a, int l, int m, int r) {
    vector<int> left(a.begin() + l, a.begin() + m + 1);
    vector<int> right(a.begin() + m + 1, a.begin() + r + 1);
    int i = 0, j = 0, k = l;
    while (i < (int)left.size() && j < (int)right.size()) {
        if (left[i] <= right[j]) a[k++] = left[i++];
        else a[k++] = right[j++];
    }
    while (i < (int)left.size()) a[k++] = left[i++];
    while (j < (int)right.size()) a[k++] = right[j++];
}

void mergeSort(vector<int>& a, int l, int r) {
    if (l >= r) return;
    int m = l + (r - l) / 2;
    mergeSort(a, l, m);
    mergeSort(a, m + 1, r);
    mergeVec(a, l, m, r);
}""",
        "image_key": "sort",
    },
    {
        "slug": "quick-sort",
        "title": "Quick Sort",
        "category": "Sorting",
        "summary": "In-place divide-and-conquer sorting using a pivot.",
        "description": "Quick Sort partitions the array around a pivot and recursively sorts partitions. It is fast on average.",
        "use_cases": "In-memory sorting\nLarge arrays\nGeneral purpose sort",
        "pros_cons": "Pros: In-place, fast average.\nCons: Worst case O(n^2).",
        "cpp_code": """int partitionVec(vector<int>& a, int l, int r) {
    int pivot = a[r];
    int i = l - 1;
    for (int j = l; j < r; ++j) {
        if (a[j] <= pivot) {
            ++i;
            swap(a[i], a[j]);
        }
    }
    swap(a[i + 1], a[r]);
    return i + 1;
}

void quickSort(vector<int>& a, int l, int r) {
    if (l >= r) return;
    int p = partitionVec(a, l, r);
    quickSort(a, l, p - 1);
    quickSort(a, p + 1, r);
}""",
        "image_key": "sort",
    },
    {
        "slug": "heap-sort",
        "title": "Heap Sort",
        "category": "Sorting",
        "summary": "Sorting by repeatedly extracting the max from a heap.",
        "description": "Heap Sort builds a max-heap and swaps the root with the end. It guarantees O(n log n) time.",
        "use_cases": "In-place sorting\nGuaranteed time bounds\nPriority scheduling",
        "pros_cons": "Pros: O(n log n) worst case, in-place.\nCons: Not stable.",
        "cpp_code": """void heapify(vector<int>& a, int n, int i) {
    int largest = i;
    int l = 2 * i + 1;
    int r = 2 * i + 2;
    if (l < n && a[l] > a[largest]) largest = l;
    if (r < n && a[r] > a[largest]) largest = r;
    if (largest != i) {
        swap(a[i], a[largest]);
        heapify(a, n, largest);
    }
}

void heapSort(vector<int>& a) {
    int n = (int)a.size();
    for (int i = n / 2 - 1; i >= 0; --i) heapify(a, n, i);
    for (int i = n - 1; i > 0; --i) {
        swap(a[0], a[i]);
        heapify(a, i, 0);
    }
}""",
        "image_key": "sort",
    },
    {
        "slug": "bubble-sort",
        "title": "Bubble Sort",
        "category": "Sorting",
        "summary": "Simple comparison sort by repeated swaps.",
        "description": "Bubble Sort compares adjacent elements and swaps them if needed. It is easy to implement but slow.",
        "use_cases": "Tiny arrays\nEducational demos",
        "pros_cons": "Pros: Very simple.\nCons: O(n^2) time.",
        "cpp_code": """void bubbleSort(vector<int>& a) {
    int n = (int)a.size();
    for (int i = 0; i < n; ++i) {
        bool swapped = false;
        for (int j = 0; j + 1 < n - i; ++j) {
            if (a[j] > a[j + 1]) {
                swap(a[j], a[j + 1]);
                swapped = true;
            }
        }
        if (!swapped) break;
    }
}""",
        "image_key": "sort",
    },
    {
        "slug": "insertion-sort",
        "title": "Insertion Sort",
        "category": "Sorting",
        "summary": "Builds a sorted prefix by inserting each element.",
        "description": "Insertion Sort is efficient for nearly sorted data and small arrays. It shifts larger elements to make space.",
        "use_cases": "Small arrays\nNearly sorted data",
        "pros_cons": "Pros: Stable, good for small n.\nCons: O(n^2) time.",
        "cpp_code": """void insertionSort(vector<int>& a) {
    for (int i = 1; i < (int)a.size(); ++i) {
        int key = a[i];
        int j = i - 1;
        while (j >= 0 && a[j] > key) {
            a[j + 1] = a[j];
            --j;
        }
        a[j + 1] = key;
    }
}""",
        "image_key": "sort",
    },
    {
        "slug": "selection-sort",
        "title": "Selection Sort",
        "category": "Sorting",
        "summary": "Selects the minimum and places it at the front.",
        "description": "Selection Sort repeatedly finds the smallest element and swaps it into position.",
        "use_cases": "Small arrays\nWhen swaps are costly",
        "pros_cons": "Pros: Simple, minimal swaps.\nCons: O(n^2) time.",
        "cpp_code": """void selectionSort(vector<int>& a) {
    int n = (int)a.size();
    for (int i = 0; i < n; ++i) {
        int minIdx = i;
        for (int j = i + 1; j < n; ++j) {
            if (a[j] < a[minIdx]) minIdx = j;
        }
        swap(a[i], a[minIdx]);
    }
}""",
        "image_key": "sort",
    },
    {
        "slug": "breadth-first-search",
        "title": "Breadth First Search",
        "category": "Graph",
        "summary": "Traverses graph level by level using a queue.",
        "description": "BFS explores neighbors in increasing distance from the start node. It is useful for shortest paths in unweighted graphs.",
        "use_cases": "Shortest path (unweighted)\nLevel order traversal\nConnectivity checks",
        "pros_cons": "Pros: Finds shortest path in unweighted graphs.\nCons: Uses extra memory for queue.",
        "cpp_code": """vector<int> bfs(const vector<vector<int>>& g, int start) {
    vector<int> dist(g.size(), -1);
    queue<int> q;
    dist[start] = 0;
    q.push(start);
    while (!q.empty()) {
        int u = q.front();
        q.pop();
        for (int v : g[u]) {
            if (dist[v] == -1) {
                dist[v] = dist[u] + 1;
                q.push(v);
            }
        }
    }
    return dist;
}""",
        "image_key": "graph",
    },
    {
        "slug": "depth-first-search",
        "title": "Depth First Search",
        "category": "Graph",
        "summary": "Traverses graph by exploring as far as possible.",
        "description": "DFS uses recursion or a stack to explore deep paths first. It is useful for cycle detection and topological tasks.",
        "use_cases": "Cycle detection\nTopological ordering\nConnectivity checks",
        "pros_cons": "Pros: Simple, low memory for sparse graphs.\nCons: Can hit recursion limits.",
        "cpp_code": """void dfs(int u, const vector<vector<int>>& g, vector<int>& visited) {
    visited[u] = 1;
    for (int v : g[u]) {
        if (!visited[v]) dfs(v, g, visited);
    }
}""",
        "image_key": "graph",
    },
    {
        "slug": "dijkstra",
        "title": "Dijkstra",
        "category": "Graph",
        "summary": "Shortest paths in graphs with non-negative weights.",
        "description": "Dijkstra uses a priority queue to expand the closest node. It finds shortest paths from one source.",
        "use_cases": "Routing\nMap distances\nNetwork optimization",
        "pros_cons": "Pros: Efficient for non-negative weights.\nCons: Not valid with negative edges.",
        "cpp_code": """vector<long long> dijkstra(const vector<vector<pair<int,int>>>& g, int start) {
    const long long INF = (1LL<<60);
    vector<long long> dist(g.size(), INF);
    priority_queue<pair<long long,int>, vector<pair<long long,int>>, greater<pair<long long,int>>> pq;
    dist[start] = 0;
    pq.push({0, start});
    while (!pq.empty()) {
        auto [d, u] = pq.top();
        pq.pop();
        if (d != dist[u]) continue;
        for (auto [v, w] : g[u]) {
            if (dist[v] > d + w) {
                dist[v] = d + w;
                pq.push({dist[v], v});
            }
        }
    }
    return dist;
}""",
        "image_key": "graph",
    },
    {
        "slug": "bellman-ford",
        "title": "Bellman-Ford",
        "category": "Graph",
        "summary": "Shortest paths with support for negative weights.",
        "description": "Bellman-Ford relaxes all edges multiple times. It can detect negative cycles.",
        "use_cases": "Graphs with negative edges\nCycle detection\nRouting with penalties",
        "pros_cons": "Pros: Handles negative weights.\nCons: O(VE) time.",
        "cpp_code": """struct Edge { int u, v, w; };

vector<long long> bellmanFord(int n, const vector<Edge>& edges, int start) {
    const long long INF = (1LL<<60);
    vector<long long> dist(n, INF);
    dist[start] = 0;
    for (int i = 0; i < n - 1; ++i) {
        bool changed = false;
        for (const auto& e : edges) {
            if (dist[e.u] < INF && dist[e.v] > dist[e.u] + e.w) {
                dist[e.v] = dist[e.u] + e.w;
                changed = true;
            }
        }
        if (!changed) break;
    }
    return dist;
}""",
        "image_key": "graph",
    },
    {
        "slug": "floyd-warshall",
        "title": "Floyd-Warshall",
        "category": "Graph",
        "summary": "All-pairs shortest paths using dynamic programming.",
        "description": "Floyd-Warshall iteratively improves distances by considering each node as an intermediate.",
        "use_cases": "Dense graphs\nAll-pairs shortest paths\nPath analysis",
        "pros_cons": "Pros: Simple, handles negative edges.\nCons: O(n^3) time.",
        "cpp_code": """void floydWarshall(vector<vector<long long>>& dist) {
    int n = (int)dist.size();
    for (int k = 0; k < n; ++k) {
        for (int i = 0; i < n; ++i) {
            for (int j = 0; j < n; ++j) {
                if (dist[i][k] + dist[k][j] < dist[i][j]) {
                    dist[i][j] = dist[i][k] + dist[k][j];
                }
            }
        }
    }
}""",
        "image_key": "graph",
    },
    {
        "slug": "kruskal",
        "title": "Kruskal",
        "category": "Graph",
        "summary": "Minimum spanning tree using sorted edges.",
        "description": "Kruskal sorts edges by weight and adds them if they do not create a cycle.",
        "use_cases": "Network design\nMinimum wiring\nClustering",
        "pros_cons": "Pros: Simple, works well on sparse graphs.\nCons: Needs edge sorting.",
        "cpp_code": """struct Edge { int u, v, w; };

struct DSU {
    vector<int> p, r;
    DSU(int n): p(n), r(n,0) { iota(p.begin(), p.end(), 0); }
    int find(int x){ return p[x]==x?x:p[x]=find(p[x]); }
    bool unite(int a,int b){
        a=find(a); b=find(b);
        if(a==b) return false;
        if(r[a]<r[b]) swap(a,b);
        p[b]=a;
        if(r[a]==r[b]) r[a]++;
        return true;
    }
};

int kruskal(int n, vector<Edge>& edges) {
    sort(edges.begin(), edges.end(), [](const Edge& a, const Edge& b){ return a.w < b.w; });
    DSU dsu(n);
    int total = 0;
    for (const auto& e : edges) {
        if (dsu.unite(e.u, e.v)) total += e.w;
    }
    return total;
}""",
        "image_key": "graph",
    },
    {
        "slug": "prim",
        "title": "Prim",
        "category": "Graph",
        "summary": "Minimum spanning tree by expanding the nearest edge.",
        "description": "Prim grows the MST from a start node using a priority queue of edges.",
        "use_cases": "Network design\nMinimum wiring\nSparse graphs",
        "pros_cons": "Pros: Efficient with priority queue.\nCons: Needs adjacency list.",
        "cpp_code": """int prim(const vector<vector<pair<int,int>>>& g) {
    const int INF = 1e9;
    int n = (int)g.size();
    vector<int> dist(n, INF);
    vector<int> used(n, 0);
    priority_queue<pair<int,int>, vector<pair<int,int>>, greater<pair<int,int>>> pq;
    dist[0] = 0;
    pq.push({0, 0});
    int total = 0;
    while (!pq.empty()) {
        auto [d, u] = pq.top();
        pq.pop();
        if (used[u]) continue;
        used[u] = 1;
        total += d;
        for (auto [v, w] : g[u]) {
            if (!used[v] && w < dist[v]) {
                dist[v] = w;
                pq.push({w, v});
            }
        }
    }
    return total;
}""",
        "image_key": "graph",
    },
    {
        "slug": "topological-sort",
        "title": "Topological Sort",
        "category": "Graph",
        "summary": "Orders DAG nodes so every edge goes forward.",
        "description": "Topological Sort uses indegrees and a queue to produce a valid order for DAGs.",
        "use_cases": "Task scheduling\nBuild systems\nDependency graphs",
        "pros_cons": "Pros: Detects cycles if order is incomplete.\nCons: Only for DAGs.",
        "cpp_code": """vector<int> topoSort(const vector<vector<int>>& g) {
    int n = (int)g.size();
    vector<int> indeg(n, 0);
    for (int u = 0; u < n; ++u) {
        for (int v : g[u]) indeg[v]++;
    }
    queue<int> q;
    for (int i = 0; i < n; ++i) if (indeg[i] == 0) q.push(i);
    vector<int> order;
    while (!q.empty()) {
        int u = q.front();
        q.pop();
        order.push_back(u);
        for (int v : g[u]) {
            if (--indeg[v] == 0) q.push(v);
        }
    }
    return order;
}""",
        "image_key": "graph",
    },
    {
        "slug": "union-find",
        "title": "Union Find",
        "category": "Data Structure",
        "summary": "Disjoint Set Union with path compression.",
        "description": "Union Find keeps track of connected components with near-constant time operations.",
        "use_cases": "Connectivity\nKruskal MST\nDynamic grouping",
        "pros_cons": "Pros: Very fast, simple.\nCons: Only supports merge and find.",
        "cpp_code": """struct DSU {
    vector<int> p, r;
    DSU(int n): p(n), r(n,0) { iota(p.begin(), p.end(), 0); }
    int find(int x){ return p[x]==x?x:p[x]=find(p[x]); }
    void unite(int a,int b){
        a=find(a); b=find(b);
        if(a==b) return;
        if(r[a]<r[b]) swap(a,b);
        p[b]=a;
        if(r[a]==r[b]) r[a]++;
    }
};""",
        "image_key": "ds",
    },
    {
        "slug": "kmp",
        "title": "KMP String Search",
        "category": "String",
        "summary": "Finds pattern occurrences in linear time.",
        "description": "KMP builds a prefix table to avoid rechecking characters. It runs in O(n + m).",
        "use_cases": "Substring search\nText editors\nDNA matching",
        "pros_cons": "Pros: Linear time, deterministic.\nCons: More complex than naive search.",
        "cpp_code": """vector<int> buildLps(const string& p) {
    vector<int> lps(p.size(), 0);
    for (int i = 1, len = 0; i < (int)p.size(); ) {
        if (p[i] == p[len]) lps[i++] = ++len;
        else if (len) len = lps[len - 1];
        else lps[i++] = 0;
    }
    return lps;
}

int kmpSearch(const string& s, const string& p) {
    if (p.empty()) return 0;
    auto lps = buildLps(p);
    for (int i = 0, j = 0; i < (int)s.size(); ) {
        if (s[i] == p[j]) {
            ++i; ++j;
            if (j == (int)p.size()) return i - j;
        } else if (j) j = lps[j - 1];
        else ++i;
    }
    return -1;
}""",
        "image_key": "string",
    },
    {
        "slug": "rabin-karp",
        "title": "Rabin-Karp",
        "category": "String",
        "summary": "Uses hashing to find patterns in strings.",
        "description": "Rabin-Karp compares rolling hash values to locate pattern matches efficiently.",
        "use_cases": "Multiple pattern search\nPlagiarism checks\nText scanning",
        "pros_cons": "Pros: Good average performance.\nCons: Hash collisions possible.",
        "cpp_code": """int rabinKarp(const string& s, const string& p) {
    const long long mod = 1000000007;
    const long long base = 911382323;
    int n = s.size(), m = p.size();
    if (m > n) return -1;
    long long ph = 0, sh = 0, power = 1;
    for (int i = 0; i < m; ++i) {
        ph = (ph * base + p[i]) % mod;
        sh = (sh * base + s[i]) % mod;
        if (i) power = (power * base) % mod;
    }
    for (int i = 0; i <= n - m; ++i) {
        if (ph == sh && s.substr(i, m) == p) return i;
        if (i < n - m) {
            sh = (sh - s[i] * power) % mod;
            if (sh < 0) sh += mod;
            sh = (sh * base + s[i + m]) % mod;
        }
    }
    return -1;
}""",
        "image_key": "string",
    },
    {
        "slug": "trie",
        "title": "Trie",
        "category": "Data Structure",
        "summary": "Prefix tree for fast string lookups.",
        "description": "Trie stores characters in a tree so prefixes can be checked quickly.",
        "use_cases": "Autocomplete\nDictionary lookup\nPrefix queries",
        "pros_cons": "Pros: Fast prefix search.\nCons: Higher memory usage.",
        "cpp_code": """struct Trie {
    struct Node {
        int next[26];
        bool end = false;
        Node() { fill(begin(next), end(next), -1); }
    };
    vector<Node> nodes = { Node() };

    void insert(const string& s) {
        int cur = 0;
        for (char c : s) {
            int idx = c - 'a';
            if (nodes[cur].next[idx] == -1) {
                nodes[cur].next[idx] = nodes.size();
                nodes.push_back(Node());
            }
            cur = nodes[cur].next[idx];
        }
        nodes[cur].end = true;
    }

    bool search(const string& s) {
        int cur = 0;
        for (char c : s) {
            int idx = c - 'a';
            if (nodes[cur].next[idx] == -1) return false;
            cur = nodes[cur].next[idx];
        }
        return nodes[cur].end;
    }
};""",
        "image_key": "ds",
    },
    {
        "slug": "segment-tree",
        "title": "Segment Tree",
        "category": "Data Structure",
        "summary": "Range queries with updates in logarithmic time.",
        "description": "Segment Tree splits the array into segments to answer range queries quickly.",
        "use_cases": "Range sum queries\nMin or max queries\nDynamic arrays",
        "pros_cons": "Pros: Fast queries and updates.\nCons: More complex to implement.",
        "cpp_code": """struct SegTree {
    int n;
    vector<long long> t;
    SegTree(int n): n(n), t(4*n, 0) {}
    void build(const vector<int>& a, int v, int l, int r) {
        if (l == r) { t[v] = a[l]; return; }
        int m = (l + r) / 2;
        build(a, v*2, l, m);
        build(a, v*2+1, m+1, r);
        t[v] = t[v*2] + t[v*2+1];
    }
    long long query(int v, int l, int r, int ql, int qr) {
        if (ql > r || qr < l) return 0;
        if (ql <= l && r <= qr) return t[v];
        int m = (l + r) / 2;
        return query(v*2, l, m, ql, qr) + query(v*2+1, m+1, r, ql, qr);
    }
    void update(int v, int l, int r, int pos, int val) {
        if (l == r) { t[v] = val; return; }
        int m = (l + r) / 2;
        if (pos <= m) update(v*2, l, m, pos, val);
        else update(v*2+1, m+1, r, pos, val);
        t[v] = t[v*2] + t[v*2+1];
    }
};""",
        "image_key": "ds",
    },
    {
        "slug": "fenwick-tree",
        "title": "Fenwick Tree",
        "category": "Data Structure",
        "summary": "Binary indexed tree for prefix sums.",
        "description": "Fenwick Tree supports prefix sum queries and point updates in O(log n).",
        "use_cases": "Prefix sums\nFrequency tables\nOnline updates",
        "pros_cons": "Pros: Simple, memory efficient.\nCons: Limited to prefix sums.",
        "cpp_code": """struct Fenwick {
    int n;
    vector<long long> bit;
    Fenwick(int n): n(n), bit(n + 1, 0) {}
    void add(int idx, long long val) {
        for (; idx <= n; idx += idx & -idx) bit[idx] += val;
    }
    long long sum(int idx) {
        long long res = 0;
        for (; idx > 0; idx -= idx & -idx) res += bit[idx];
        return res;
    }
    long long rangeSum(int l, int r) {
        return sum(r) - sum(l - 1);
    }
};""",
        "image_key": "ds",
    },
    {
        "slug": "knapsack-01",
        "title": "0/1 Knapsack",
        "category": "Dynamic Programming",
        "summary": "Max value within weight limit with each item used once.",
        "description": "0/1 Knapsack uses DP to decide include/exclude for each item.",
        "use_cases": "Budget planning\nResource allocation\nSubset optimization",
        "pros_cons": "Pros: Optimal result.\nCons: O(nW) time.",
        "cpp_code": """int knapsack01(const vector<int>& w, const vector<int>& v, int W) {
    int n = (int)w.size();
    vector<int> dp(W + 1, 0);
    for (int i = 0; i < n; ++i) {
        for (int cap = W; cap >= w[i]; --cap) {
            dp[cap] = max(dp[cap], dp[cap - w[i]] + v[i]);
        }
    }
    return dp[W];
}""",
        "image_key": "dp",
    },
    {
        "slug": "lcs",
        "title": "Longest Common Subsequence",
        "category": "Dynamic Programming",
        "summary": "Finds the longest subsequence common to two strings.",
        "description": "LCS uses DP to compare prefixes and build the longest shared subsequence length.",
        "use_cases": "Diff tools\nDNA alignment\nSimilarity checks",
        "pros_cons": "Pros: Optimal subsequence length.\nCons: O(nm) time.",
        "cpp_code": """int lcs(const string& a, const string& b) {
    int n = a.size(), m = b.size();
    vector<vector<int>> dp(n + 1, vector<int>(m + 1, 0));
    for (int i = 1; i <= n; ++i) {
        for (int j = 1; j <= m; ++j) {
            if (a[i - 1] == b[j - 1]) dp[i][j] = dp[i - 1][j - 1] + 1;
            else dp[i][j] = max(dp[i - 1][j], dp[i][j - 1]);
        }
    }
    return dp[n][m];
}""",
        "image_key": "dp",
    },
    {
        "slug": "lis",
        "title": "Longest Increasing Subsequence",
        "category": "Dynamic Programming",
        "summary": "Finds the length of the longest increasing subsequence.",
        "description": "LIS can be solved in O(n log n) using a patience sorting idea.",
        "use_cases": "Sequence analysis\nTrend detection\nOptimization problems",
        "pros_cons": "Pros: Fast O(n log n).\nCons: More complex to understand.",
        "cpp_code": """int lis(const vector<int>& a) {
    vector<int> tail;
    for (int x : a) {
        auto it = lower_bound(tail.begin(), tail.end(), x);
        if (it == tail.end()) tail.push_back(x);
        else *it = x;
    }
    return (int)tail.size();
}""",
        "image_key": "dp",
    },
    {
        "slug": "kadane",
        "title": "Kadane Algorithm",
        "category": "Dynamic Programming",
        "summary": "Maximum subarray sum in linear time.",
        "description": "Kadane keeps the best sum ending at each position and tracks the global maximum.",
        "use_cases": "Profit streaks\nSignal analysis\nPerformance windows",
        "pros_cons": "Pros: O(n) time, simple.\nCons: Only for contiguous subarrays.",
        "cpp_code": """long long kadane(const vector<int>& a) {
    long long best = a[0], cur = a[0];
    for (int i = 1; i < (int)a.size(); ++i) {
        cur = max<long long>(a[i], cur + a[i]);
        best = max(best, cur);
    }
    return best;
}""",
        "image_key": "dp",
    },
    {
        "slug": "sieve-of-eratosthenes",
        "title": "Sieve of Eratosthenes",
        "category": "Math",
        "summary": "Generates primes up to N efficiently.",
        "description": "The Sieve marks multiples of each prime. It is a classic prime generation method.",
        "use_cases": "Prime queries\nNumber theory\nPreprocessing",
        "pros_cons": "Pros: Fast for many primes.\nCons: Needs memory for array.",
        "cpp_code": """vector<int> sieve(int n) {
    vector<bool> isPrime(n + 1, true);
    isPrime[0] = isPrime[1] = false;
    for (int i = 2; i * i <= n; ++i) {
        if (isPrime[i]) {
            for (int j = i * i; j <= n; j += i) isPrime[j] = false;
        }
    }
    vector<int> primes;
    for (int i = 2; i <= n; ++i) if (isPrime[i]) primes.push_back(i);
    return primes;
}""",
        "image_key": "math",
    },
    {
        "slug": "euclidean-gcd",
        "title": "Euclidean GCD",
        "category": "Math",
        "summary": "Finds greatest common divisor using remainder.",
        "description": "Euclidean algorithm repeatedly replaces the pair with (b, a % b).",
        "use_cases": "Fraction simplification\nNumber theory\nCryptography",
        "pros_cons": "Pros: Very fast, simple.\nCons: Only for integers.",
        "cpp_code": """int gcd(int a, int b) {
    while (b != 0) {
        int t = a % b;
        a = b;
        b = t;
    }
    return a;
}""",
        "image_key": "math",
    },
    {
        "slug": "binary-exponentiation",
        "title": "Binary Exponentiation",
        "category": "Math",
        "summary": "Fast power computation in logarithmic time.",
        "description": "Binary exponentiation squares the base and halves the exponent.",
        "use_cases": "Modular arithmetic\nFast powers\nExponentiation",
        "pros_cons": "Pros: O(log n) time.\nCons: Must handle overflow.",
        "cpp_code": """long long binPow(long long a, long long e) {
    long long res = 1;
    while (e > 0) {
        if (e & 1) res = res * a;
        a = a * a;
        e >>= 1;
    }
    return res;
}""",
        "image_key": "math",
    },
    {
        "slug": "sliding-window",
        "title": "Sliding Window",
        "category": "Technique",
        "summary": "Moves a window to maintain a running answer.",
        "description": "Sliding Window keeps a contiguous range and updates it in O(1) per move.",
        "use_cases": "Max sum in range\nSubstring constraints\nTwo-pointer patterns",
        "pros_cons": "Pros: Linear time solutions.\nCons: Only for contiguous ranges.",
        "cpp_code": """int maxWindowSum(const vector<int>& a, int k) {
    if ((int)a.size() < k) return 0;
    int cur = 0;
    for (int i = 0; i < k; ++i) cur += a[i];
    int best = cur;
    for (int i = k; i < (int)a.size(); ++i) {
        cur += a[i] - a[i - k];
        best = max(best, cur);
    }
    return best;
}""",
        "image_key": "tech",
    },
]
