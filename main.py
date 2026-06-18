class Product:
    def __init__(self, id, name, price, quantity_sold, discount):
        self.id = id 
        self.name = name 
        self.price = price
        self.quantity_sold = quantity_sold
        self.discount = discount 
        
        self.total_revenue = 0
        self.revenue_type = ""
        
        self.calculate_revenue()
        self.classify_revenue()
        
    def calculate_revenue(self):
        revenue = self.price * self.quantity_sold - self.discount 
        if revenue < 0: 
            revenue = 0 
        self.total_revenue = revenue 
        
    def classify_revenue(self): 
        revenue = self.total_revenue
        if revenue < 5_000_000: 
            self.revenue_type = "thấp"
        elif revenue < 20_000_000:
            self.revenue_type = "trung bình"
        elif revenue < 50_000_000: 
            self.revenue_type = "khá"
        else:
            self.revenue_type = "cao"
            
class ProductManager:
    def __init__(self):
        self.products = []
        
    def input_float(self, message):
        while True:
            try:
                value = float(input(message))
                if value >= 0:
                    return value
                else:
                    print("Giá trị phải >= 0. Vui lòng nhập lại!")
            except ValueError: 
                print("Vui lòng nhập số hợp lệ!")
                
    def find_product_by_id(self, product_id):
        for product in self.products:
            if product.id == product_id:
                return product
        return None


    def show_all(self):
        if not self.products:
            print("Chưa có sản phẩm nào trong danh sách!")
            return
        print("--- DANH SÁCH SẢN PHẨM ---")
        for p in self.products:
            print(f"ID: {p.id} | Tên: {p.name} | Doanh thu: {p.total_revenue:,.0f} ({p.revenue_type})")

    def add_product(self):
        p_id = input("Nhập ID sản phẩm: ").strip()
        if self.find_product_by_id(p_id):
            print("Lỗi: ID này đã tồn tại!")
            return
            
        name = input("Nhập tên sản phẩm: ").strip()
        price = self.input_float("Nhập giá sản phẩm: ")
        qty = self.input_float("Nhập số lượng đã bán: ")
        discount = self.input_float("Nhập số tiền giảm giá: ")
        
        new_prod = Product(p_id, name, price, qty, discount)
        self.products.append(new_prod)
        print("Đã thêm sản phẩm thành công!")

    def update_product(self):
        p_id = input("Nhập ID sản phẩm cần cập nhật: ").strip()
        product = self.find_product_by_id(p_id)
        if product:
            product.name = input("Nhập tên mới: ").strip()
            product.price = self.input_float("Nhập giá mới: ")
            product.quantity_sold = self.input_float("Nhập số lượng bán mới: ")
            product.discount = self.input_float("Nhập giảm giá mới: ")
            
            product.calculate_revenue()
            product.classify_revenue()
            print("Cập nhật thành công!")
        else:
            print("Không tìm thấy sản phẩm có ID này!")

    def delete_product(self):
        p_id = input("Nhập ID sản phẩm cần xóa: ").strip()
        product = self.find_product_by_id(p_id)
        if product:
            self.products.remove(product)
            print("Xóa sản phẩm thành công!")
        else:
            print("Không tìm thấy sản phẩm có ID này!")

    def statistics(self):
        if not self.products:
            print("Chưa có sản phẩm để thống kê!")
            return
        total_all = sum(p.total_revenue for p in self.products)
        print(f"\n=> TỔNG DOANH THU TOÀN BỘ SẢN PHẨM: {total_all:,.0f} VND")

def show_menu(): 
    print("""
=============================
1. HIỂN THỊ DANH SÁCH SẢN PHẨM 
2. THÊM SẢN PHẨM MỚI
3. CẬP NHẬT SẢN PHẨM 
4. XÓA SẢN PHẨM 
5. TÌM KIẾM SẢN PHẨM 
6. THỐNG KÊ DOANH THU 
7. THOÁT 
=============================
    """)
        
def main():
    manager = ProductManager()
    while True:
        show_menu()
        choice = input("Mời bạn nhập lựa chọn: ").strip()
        
        if choice == "1": 
            manager.show_all()
        elif choice == "2": 
            manager.add_product()
        elif choice == "3":
            manager.update_product()
        elif choice == "4":
            manager.delete_product()
        elif choice == "":
            manager.search_product()
        elif choice == "6": 
            manager.statistics()
        elif choice == "7":
            print("Tạm biệt bạn nha!")
            break
        else: 
            print("Lựa chọn không hợp lệ. Vui lòng nhập lại!")
            

if __name__ == "__main__":
    main()