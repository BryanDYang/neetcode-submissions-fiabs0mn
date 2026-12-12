#include <iostream>
#include <string>

using namespace std;

// Abstract product
class Vehicle {
public:
    virtual ~Vehicle() = default;
    virtual string getType() = 0;
};

// Concrete products
class Car : public Vehicle {
public:
    string getType() override {
        return "Car";
    }
};

class Bike : public Vehicle {
public:
    string getType() override {
        return "Bike";
    }
};

class Truck : public Vehicle {
public:
    string getType() override {
        return "Truck";
    }
};

class VehicleFactory {
public:
    virtual ~VehicleFactory() = default;
    virtual Vehicle* createVehicle() = 0;
};

class CarFactory : public VehicleFactory {
    Vehicle *createVehicle() override
    {
        return new Car();
    }
};

class BikeFactory : public VehicleFactory {
    Vehicle *createVehicle() override
    {
        return new Bike();
    }
};

class TruckFactory : public VehicleFactory {
    Vehicle *createVehicle() override
    {
        return new Truck();
    }
};
