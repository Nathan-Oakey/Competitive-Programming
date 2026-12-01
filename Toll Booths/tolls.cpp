#include <iostream>

using namespace std;

int main() {
    int n, t = 0, m = 0; cin >> n;
    for (int i = 0; i < n; i++) {
        char l; int a; cin >> l >> a;
        l == 'T' ? t += a : t -= a;
        if (t > m) m = t;
    }
    cout << (m > 0 ? m : 0) << "\n";
}
