#include <iostream>
using namespace std;
int main() {
    int n, r = 0, s = 0; cin >> n;
    for (int i = 0; i < n; i++) {
        int b, t; cin >> b >> t;
        r += (b - t);
        if (r < 0) {
            s += abs(r);
            r = 0;
        }
    }
    cout << s << "\n";
}