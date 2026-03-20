#!/home/marci-chann/Sandbox/pyDev/client/.venv/bin/python

import sys
import requests

url = "http://127.0.0.1:8000"

#======================  VIEW  ============================#
def view():
    print("List of Orders")
    
    try:
        response = requests.get(f"{url}/orders")
        response.raise_for_status()
    except requests.RequestException:
        print("Fetch Error")
        return

    orders = response.json()
    if not orders:
        print("No orders found.")
        return

    for order in orders:
        # Use server's order_id, not enumerate index
        print(f"ID: {order['order_id']} | Name: {order['student_name']} | "
              f"Document Name: {order['document_name']} | "
              f"Number of Pages: {order['pages']} | "
              f"Page Type: {order['print_type']} | "
              f"Total Cost: {order['total_cost']}")

#========================  SEARCH  ==========================#
def search(args):
    print("Searching...")
    
    try:
        order_id = int(args[1])
    except (IndexError, ValueError):
        print("Invalid ID")
        return

    try:
        response = requests.get(f"{url}/orders/{order_id}")
        if response.status_code == 404:
            print("Order not found")
            return
        response.raise_for_status()
    except requests.RequestException:
        print("An Err Occured...")
        return

    order = response.json()
    print(f"Name: {order['student_name']} | Document Name: {order['document_name']} | "
          f"Number of Pages: {order['pages']} | Page Type: {order['print_type']} | "
          f"Total Cost: {order['total_cost']}")

#========================  ORDER  ===========================#
def order(args):
    try:
        student_name = args[1]
        document_name = args[2]
        pages = int(args[3])
        print_type = args[4]
    except (IndexError, ValueError):
        print("Invalid order format")
        return

    data = {
        "student_name": student_name,
        "document_name": document_name,
        "pages": pages,
        "print_type": print_type
    }

    response = requests.post(f"{url}/orders", json=data)
    response.raise_for_status()
    print("Order sent!")
   

#=========================  MAIN  ============================#
def main():
    if len(sys.argv) < 2:
        print("No command provided")
        return

    cmnd = sys.argv[1].lower()

    if cmnd == "order":
        order(sys.argv[1:])
    elif cmnd == "search":
        search(sys.argv[1:])
    elif cmnd == "view":
        view()
    else:
        print("Invalid Format")

if __name__ == "__main__":
    main()
