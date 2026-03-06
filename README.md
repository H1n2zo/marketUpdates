# Online Market — FastAPI Backend

PROJECT OVERVIEW
The Online Market Updates system is a centralized platform that aggregates information from all participating market shops across different sectors. Buyers can discover products, compare prices, locate sellers, and confirm availability — all without a physical visit.

PROBLEM STATEMENT
•	Manual visits to stores just to check if a seller is open or a product is available 
•	Reluctance to directly ask sellers about product prices 
•	No way to know which seller or stall carries a specific product 
•	Unfamiliarity with market layout (meat, fish and tools and etc)

SYSTEM GOALS
Product View — Allow buyers to browse all available products across market sectors-
Price Range View — Display min/max price ranges per product
Availability Status — Indicate whether a seller is currently open
Location Mapping — Show the space/stall location of each seller

PRIMARY USERS
•	Market Head — Manages the platform, oversees seller accounts, ensures data accuracy 
•	Seller — Lists products, sets prices, updates availability and location 
•	Buyer — Browses products, views prices, checks availability, finds seller locations

FUNCTIONAL REQUIREMENTS
•	Buyers can search and browse products by name, category, and sector
•	Each product displays a price range from available sellers
•	Each product shows a list of sellers who carry it
•	Sellers can toggle availability status (Open/Closed)
• Buyers can filter products and sellers by availability
•	Each seller profile displays their stall or space location
•	Market Heads can add, edit, or remove seller accounts
•	Sellers can create and manage their product listings
•	Platform displays a market sector map for navigation
•	Buyers can view a seller profile with full product inventor
NON-FUNCTIONAL REQUIREMENTS
•	Performance: Pages load within 3 seconds under normal traffic
•	Availability: 99% uptime during market operating hours
•	Usability: Interface must be intuitive for non-technical users
•	Scalability: Supports new market sectors without rebuilding
•	Security: Seller and Market Head accounts require authentication
•	Mobile: Platform must be fully functional on mobile devices

