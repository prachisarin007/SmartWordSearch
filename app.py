#include <iostream>
#include <iomanip>
using namespace std;
// Helper function used to demonstrate default-rate evaluation
double getDefaultRate()
{
cout << "getDefaultRate() evaluated." << endl;CLS
cout << "Default rate = Rs. 5.00/km" << endl;
return 5.0;
}
// Inline function with a default parameter
inline double calculateFare(double distance,
double ratePerKm = 5.0)
{
return distance * ratePerKm;
}
// Function overloaded with one parameter
void showFare(double distance)
{
cout << "showFare(double distance) called." << endl;
double fare = calculateFare(distance, getDefaultRate());
cout << fixed << setprecision(2);
cout << "Fare = Rs. " << fare << endl;
}
// Function overloaded with two parameters
void showFare(double distance, double rate)
{
cout << "showFare(double distance, double rate) called." << endl;
double fare = calculateFare(distance, rate);

cout << fixed << setprecision(2);
cout << "Fare = Rs. " << fare << endl;
}
int main()
{
double distance;
int choice;
cout << "========== TRAVEL FARE CALCULATOR ==========" << endl;
cout << "\nChoose transport mode:" << endl;
cout << "1. Bus" << endl;
cout << "2. Cab" << endl;
cout << "Enter your choice: ";
cin >> choice;
cout << "Enter distance in km: ";
cin >> distance;
if (choice == 1)
{
cout << "\nCustomer chooses: BUS" << endl;
cout << "Calling calculateFare() with default rate..." << endl;
// Second argument is omitted.
// The default rate is used.
double busFare = calculateFare(distance);
cout << fixed << setprecision(2);
cout << "Bus Fare = Rs. " << busFare << endl;
cout << "\nCalling showFare(distance)..." << endl;
showFare(distance);
}
else if (choice == 2)
{
double cabRate;
cout << "\nCustomer chooses: CAB" << endl;
cout << "Enter cab rate per km: ";
cin >> cabRate;
cout << "\nCalling calculateFare() with supplied rate..." << endl;
double cabFare = calculateFare(distance, cabRate);
cout << fixed << setprecision(2);

cout << "Cab Fare = Rs. " << cabFare << endl;
cout << "\nCalling showFare(distance, rate)..." << endl;
showFare(distance, cabRate);
}
else
{
cout << "Invalid choice." << endl;
}
cout << "\n========== END ==========" << endl;
return 0;
}