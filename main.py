from utils.logger import Logger

from models.customer import Customer

logger = Logger("Main")

def main():
    logger.info("Starting the application...")

    customer = Customer("001", "Joe Moleti", "joe@email.com", "39120022")
    logger.info(customer.describe())

    logger.info("Application finished.")

if __name__ == "__main__":
    main()