#include <iostream>
#include <string>

using namespace std;

int main() {
    string s;
    while (cin >> s && s != "#") {
        int p = 0;
        for (char c : s) if (c == '1') p++;
        char l = s[s.size() - 1];
        s = s.substr(0, s.size() - 1);
        if (l == 'o') {
            if (p % 2 == 0) cout << s << 1 << "\n";
            else cout << s << 0 << "\n";
        }
        else {
            if (p % 2 == 0) cout << s << 0 << "\n";
            else cout << s << 1 << "\n";
        }
    }
}