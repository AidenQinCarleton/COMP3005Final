| **attribute** | **comment** |
| --- | --- |
| product_title | the title of the ASMR |
| product_circle | the circle that produced the ASMR |
| product_VA | the voice actor of the ASMR |
| product_price | the price of the ASMR |
| product_URL | the URL of the ASMR |
| rj_number | the RJ number of the ASMR |
| circle_name | the name of the circle |
| circle_URL | the URL of the circle |
| rg_number | the RG number of the circle |
| circle_VA | the voice actor who has worked with the circle |
| VA_name | the name of the voice actor |
| VA_circle | the circle that the voice actor has worked with |
| VA_id | auto incrementing ID for the voice actor |

rj_number will determine the product_title, product_circle, product_price, and product_URL.

rg_number will determine the circle_name and circle_URL.

VA_id will determine the VA_name.

rj_number and VA_id will be used for a N to N relationship.

rg_number and VA_id will be used for a N to N relationship.