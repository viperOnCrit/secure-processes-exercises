import logging
logger = logging.getLogger(__name__)

def createLogger(fileName):
    logging.basicConfig(
        filename=fileName, 
        level=logging.DEBUG,
        format='%(asctime)s:%(message)s'
    )
    logger.info('logger created')
    return logger

def simpleDiv(a, b):
    logger.info(f'running simpleDiv with args a:{a}, b:{b}')
    return a/b 

def mul(a, b):
    logger.info(f'running mult with args a:{a}, b:{b}')
    return a*b 

def add(a, b):
    logger.info(f'running add with args a:{a}, b:{b}')
    return a + b 

def sub(a, b):
    logger.info(f'running sub with args a:{a}, b:{b}')
    return a - b 

def main():
    logger = createLogger('myapp.log')
    logger.info("The calculator application has started...")
    simpleDiv(4, 2)
    mul(3,7)
    add(9,10)
    sub(52,10)
    logger.info('calc is finished')



if __name__ == '__main__':
    main()
