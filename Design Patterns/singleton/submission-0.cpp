class Singleton {
private:
    string value;
    Singleton() = default;
    Singleton(const Singleton&) = delete;
    Singleton& operator=(const Singleton&) = delete;

public:

    static Singleton *getInstance() {
        static Singleton instance;  // created once, thread-safe in c++11+
        return &instance;
    }

    string getValue() {
        return value;
    }

    void setValue(string &value) {
        this->value = value;
    }
};
