#include <iostream>
#include <unordered_map>
using namespace std;

int main() {
    unordered_map<string, int> m;
    int h, n; cin >> h >> n >> m["standard"] >> m["fire"] >> m["ice"] >> m["light"];

    for (int i = 0; i < n; i++) {
        string s; cin >> s;
        h -= m[s];
    }
    h <= 0 ? (cout << "dead\n") : (cout << h << "\n");
}