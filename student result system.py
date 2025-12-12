class student:
    def __init__(self,name,reg_no):
        self.name = name
        self.reg_no = reg_no
class internalmarks(student):
    def __init__(self,name,reg_no,internal_marks):
        super().__init__(name,reg_no)
        self.internal_marks = internal_marks
    def display_internal(self):
        print(f"Name:{self.name}")
        print(f"Reg No:{self.reg_no}")
        print(f"Internal marks:{self.internal_marks}")
class externalmarks(student):
    def __init__(self,name,reg_no,external_marks):
        super().__init__(name,reg_no)
        self.external_marks = external_marks
    def display_external(self):
        print(f"Name:{self.name}")
        print(f"Reg No:{self.reg_no}")
        print(f"External marks:{self.external_marks}")
if __name__ == "__main__":
    internal = internalmarks("Arun","S101","40")
    external = externalmarks("Arun","S101","55")
    print("---- Internal Marks ----")
    internal.display_internal()
    print("\n---- External Marks ----")
    external.display_external()
    final_result = internal.internal_marks + external.external_marks
    print(f"\nfinal result for {internal.name}:{final_result}marks")