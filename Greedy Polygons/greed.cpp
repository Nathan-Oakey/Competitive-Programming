#include <iostream>
#include <cmath>
#include <iomanip>
using namespace std;
int main() {
    const double PI = acos(-1.0);
    int t; cin >> t;
    while (t--) {
        double n, l, d, g; cin >> n >> l >> d >> g;
        double R = g * d;
        double o = n * l * l / (4 * tan(PI / n));
        double r = n * l * R;
        double c = PI * R * R;

        cout << fixed << setprecision(10) << o + r + c << "\n";
    }
}