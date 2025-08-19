import sqlite3
import argparse

import init
import circle
import product
import VA
import work_for
import product_va


# Main function to parse arguments and execute commands
def main():

    # Initialize the database
    init.init_db()

    parser = argparse.ArgumentParser(description='Manage the database')
    subparsers = parser.add_subparsers(dest='command', help='description')

    # Add circle
    add_circle_parser = subparsers.add_parser('add_circle', help='Add a circle')
    add_circle_parser.add_argument('rg_number', help='RG number of the circle')
    add_circle_parser.add_argument('name', help='Name of the circle')
    add_circle_parser.add_argument('url', help='URL of the circle')

    # Add product
    add_product_parser = subparsers.add_parser('add_product', help='Add a product')
    add_product_parser.add_argument('rj_number', help='RJ number of the product')
    add_product_parser.add_argument('title', help='Title of the product')
    add_product_parser.add_argument('url', help='URL of the product')
    add_product_parser.add_argument('circle_id', help='RG number of the circle')
    add_product_parser.add_argument('price', help='Price of the product')

    # Add VA
    add_va_parser = subparsers.add_parser('add_va', help='Add a VA')
    add_va_parser.add_argument('name', help='Name of the VA')

    # Add work_for
    add_work_for_parser = subparsers.add_parser('add_work_for', help='Add a work_for')
    add_work_for_parser.add_argument('va_id', help='ID of the VA')
    add_work_for_parser.add_argument('circle_id', help='RG number of the circle')

    # Add product_va
    add_product_va_parser = subparsers.add_parser('add_product_va', help='Add a product_va')
    add_product_va_parser.add_argument('product_id', help='ID of the product')
    add_product_va_parser.add_argument('va_id', help='ID of the VA')

    # List circles
    subparsers.add_parser('list_circles', help='List all circles')

    # List products
    subparsers.add_parser('list_products', help='List all products')

    # List products by VA
    list_products_by_va_parser = subparsers.add_parser('list_products_by_va', help='List products by VA')
    list_products_by_va_parser.add_argument('va_id', help='ID of the VA')

    # List VAs
    subparsers.add_parser('list_vas', help='List all VAs')

    # List VAs by circle
    list_va_by_circle_parser = subparsers.add_parser('list_va_by_circle', help='List VAs by circle')
    list_va_by_circle_parser.add_argument('circle_id', help='RG number of the circle')

    # List VAs by product
    list_va_by_product_parser = subparsers.add_parser('list_va_by_product', help='List VAs by product')
    list_va_by_product_parser.add_argument('product_id', help='RJ number of the product')

    # List products by circle
    list_products_by_circle_parser = subparsers.add_parser('list_products_by_circle', help='List products by circle')
    list_products_by_circle_parser.add_argument('circle_id', help='RG number of the circle')

    # Delete VA
    delete_va_parser = subparsers.add_parser('delete_va', help='Delete a VA')
    delete_va_parser.add_argument('id', help='ID of the VA')

    # Delete circle
    delete_circle_parser = subparsers.add_parser('delete_circle', help='Delete a circle')
    delete_circle_parser.add_argument('rg_number', help='RG number of the circle')

    # Delete product
    delete_product_parser = subparsers.add_parser('delete_product', help='Delete a product')
    delete_product_parser.add_argument('rj_number', help='RJ number of the product')

    args = parser.parse_args()

    connection = sqlite3.connect(init.DB_NAME)
    cursor = connection.cursor()

    if args.command == 'add_circle':
        circle.add_circle(args.rg_number, args.name, args.url)
        print('Circle added')
    elif args.command == 'add_product':
        if circle.search_circle(args.circle_id) is None:
            print('Circle not found')
            print('Creating circle...')
            print('Please enter the circle name and URL')
            name = input('Name: ')
            url = input('URL: ')
            circle.add_circle(args.circle_id, name, url)
            print('Circle created')

        VA_num = input('How many VAs involve in this product? ')
        if not VA_num.isdigit():
            print('Invalid number')
            return
        VA_num = int(VA_num)
        # list all VA
        print(VA.list_vas())

        for i in range(VA_num):
            va_id = input('Enter VA ID(-1 if VA not in database): ')
            if va_id == '-1':
                name = input('Enter VA name: ')
                va_id = VA.add_va(name)
                print('VA added')
            else:
                if va_id.isdigit():
                    va_id = int(va_id)
                    if VA.search_va_by_id(va_id) is None:
                        print('VA not found')
                        return
                else:
                    print('Invalid ID')
                    return
            work_for.add_work_for(va_id, args.circle_id)
            product_va.add_product_va(args.rj_number, va_id)

        product.add_product(args.rj_number, args.title, args.url, args.circle_id, args.price)
        print('Product added')
    elif args.command == 'add_va':
        VA.add_va(args.name)
        print('VA added')
    elif args.command == 'add_work_for':
        work_for.add_work_for(args.va_id, args.circle_id)
        print('work_for relationship added')
    elif args.command == 'add_product_va':
        product_va.add_product_va(args.product_id, args.va_id)
        print('product_va relationship added')
    elif args.command == 'list_circles':
        print(circle.list_circles())
    elif args.command == 'list_products':
        print(product.list_products())
    elif args.command == 'list_products_by_va':
        print(product_va.list_products_by_va(args.va_id))
    elif args.command == 'list_vas':
        print(VA.list_vas())
    elif args.command == 'list_va_by_circle':
        print(work_for.list_va_by_circle(args.circle_id))
    elif args.command == 'list_va_by_product':
        print(product_va.list_vas_by_product(args.product_id))
    elif args.command == 'list_products_by_circle':
        print(product.list_products_by_circle(args.circle_id))
    elif args.command == 'delete_va':
        product_va.delete_product_va(args.id)
        work_for.delete_work_for_by_va(args.id)
        VA.delete_va(args.id)
    elif args.command == 'delete_circle':
        work_for.delete_work_for_by_circle(args.rg_number)
        product.delete_product_by_circle(args.rg_number)
        circle.delete_circle(args.rg_number)
    elif args.command == 'delete_product':
        product_va.delete_product_va(args.rj_number)
        product.delete_product(args.rj_number)

    connection.close()

if __name__ == '__main__':
    main()