#include <iostream>
#include <cstdlib>
#include <ctime>
#include <thread>
#include <chrono>

using namespace std;

int main() {

    srand(time(0));

    cout << "ESP32 Web Server Started\n";
    cout << "IP Address: 192.168.1.5\n\n";

    while(true) {

        int temp = 24 + rand() % 12;
        int hum = 40 + rand() % 41;

        cout << "Temperature: " << temp << " C" << endl;
        cout << "Humidity: " << hum << " %" << endl;

        cout << "------------------------" << endl;

        this_thread::sleep_for(chrono::seconds(3));
    }

    return 0;
}