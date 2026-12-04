#include <iostream>

using namespace std;

int main() {
    int b, c; cin >> b >> c;
    if (b > c) cout << 0 << "\n";
    if (b == c) cout << c << "\n";
    if (c > b) cout << b + 1 << "\n";
}