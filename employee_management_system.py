class Employee:
    empcount = 0
    incmt = 1.10

    def __init__(self, first, last, salary):
        self.first = first
        self.last = last
        self.salary = salary
        self.email = first.lower() + "." + last.lower() + "@quastech.com"
        Employee.empcount += 1

    def fullname(self):
        return f"{self.first.title()} {self.last.title()}"

    def increment(self):
        self.salary = int(self.salary * Employee.incmt)


class Developer(Employee):
    def __init__(self, first, last, salary, prog_lang):
        super().__init__(first, last, salary)
        self.prog_lang = prog_lang


class Manager(Employee):
    def __init__(self, first, last, salary, empl=None):
        super().__init__(first, last, salary)
        self.employees = empl if empl is not None else []

    def add_emp(self, emp):
        if emp not in self.employees:
            self.employees.append(emp)

    def remove_emp(self, emp):
        if emp in self.employees:
            self.employees.remove(emp)

    def print_emp(self):
        for empl in self.employees:
            print(" -->", empl.fullname())


if __name__ == "__main__":
    dev1 = Developer("john", "doe", 60000, "Python")
    dev2 = Developer("jane", "smith", 65000, "Java")

    mgr = Manager("alice", "brown", 90000)
    mgr.add_emp(dev1)
    mgr.add_emp(dev2)

    print("Total employees:", Employee.empcount)
    print("Manager:", mgr.fullname(), "|", mgr.email)
    print("Team managed by", mgr.fullname(), ":")
    mgr.print_emp()

    print("\nBefore increment:", dev1.fullname(), "-> ₹", dev1.salary)
    dev1.increment()
    print("After increment: ", dev1.fullname(), "-> ₹", dev1.salary)

    mgr.remove_emp(dev2)
    print("\nAfter removing", dev2.fullname(), "-> Team:")
    mgr.print_emp()
