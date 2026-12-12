#include <iostream>
#include <unordered_map>
#include <queue>
#include <vector>
#include <string>
using namespace std;
int main() {
    int n; cin >> n;
    string s; cin >> s;

    unordered_map<string, vector<string> > g;
    for(int i = 0; i < n; i++) {
        string a, b; cin >> a >> b;
        g[a].push_back(b);
    }

    queue<string> q;
    unordered_map<string, int> d;
    q.push(s);
    d[s] = 0;

    while (!q.empty()) {
        string c = q.front();
        q.pop();

        for (string n : g[c]) {
            if (n == s) {
                cout << d[c] + 1 << "\n";
                return 0;
            }
            if (d.find(n) == d.end()) {
                d[n] = d[c] + 1;
                q.push(n);
            }
        }
    }
    cout << "NO BLACK HOLE\n";
}