#include <iostream> 
#include <vector>
using namespace std;

int main() {
    vector<int> p = {4, 2, 6, 2, 1, 1, 5, 2, 6, 1, 1, 2, 5, 2, 3};

    vector<vector<int> > g;
    int R, C; cin >> R >> C;
    for (int r = 0; r < R; r++) {
        vector<int> v(C);
        for (int c = 0; c < C; c++) cin >> v[c];
        g.push_back(v);
    }
    bool m = false;
    for (int r = 0; r < R - 4; r++) {
        for (int c = 0; c < C - 2; c++) {
            int count = 0;
            m = true;
            for (int i = 0; i < 5 && m; i++) {
                for (int j = 0; j < 3; j++) {
                    if (g[r + i][c + j] != p[count]) {
                        m = false;
                        break;
                    }
                    count++;
                }
            }
            if (m) {
                cout << r + 1 << " " << c + 1 << "\n";
                break;
            }
        }
        if (m) break;
    }
    if (!m) cout << "-1\n";
}