import calc
import logging
logger = logging.getLogger(__name__)

def main():
    logging.basicConfig(
        filename='myapp.log', 
        level=logging.DEBUG,
        format='%(asctime)s:%(message)s'
    )
    logger.info('This is for the demonstration of workshop 10.')
    logger.info('The calculator application has started...')
    
    a, b = 2, 1
    logger.info(f'The arguments that were provided -> a:{a}, b:{b}')
    result = calc.add(a, b)
    
    logger.info('Finished')

if __name__ == '__main__':
    main()