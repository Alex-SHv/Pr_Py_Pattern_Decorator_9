#  интерфейс
class DataSource:
    def write_data(self, data): 
           pass
    def read_data(self): 
           return ""

class FileDataSource(DataSource):
    def __init__(self, filename):
        self.filename = filename
        self._content = ""
    def write_data(self, data):
        print(f"   Файл, Записано в {self.filename}")
        self._content = data
    def read_data(self):
        print(f"   Файл, Считано из {self.filename}")
        return self._content

# родитель декораторов.
class DataSourceDecorator(DataSource):
    def __init__(self, source):
        self.wrap = source
    def write_data(self, data):
        self.wrap.write_data(data)
    def read_data(self):
        return self.wrap.read_data()

# декоратор шифрования
class EncryptionDecorator(DataSourceDecorator):
    def write_data(self, data):
        print("-> Шифрование (сдвиг ASCII +1)")
        result = ""
        for char in data:
            code = ord(char)
            new_code = code + 1            
            new_char = chr(new_code)
            result = result + new_char            
        super().write_data(result)

    def read_data(self):
        data = super().read_data()
        print("<- Расшифровка (сдвиг ASCII -1)")
        result = ""
        for char in data:
            result = result + chr(ord(char) - 1)            
        return result        

# декоратор сжатия
class CompressionDecorator(DataSourceDecorator):
    def write_data(self, data):
        print("-> Сжатие (замена пробелов на запятые)")
        result = data.replace(" ", ",")
        super().write_data(result)

    def read_data(self):
        data = super().read_data()
        print("<- Распаковка (замена запятых на пробелы)")
        result = data.replace(",", " ")
        return result

class SalaryManager:
    def __init__(self, source):
        self.source = source
    def load(self):
        return self.source.read_data()
    def save(self, data):
        self.source.write_data(data)

# логику сборки
class ApplicationConfigurator:
    def configuration_example(self, encryption_enabled=False, compression_enabled=False):
        source = FileDataSource("salary.txt")
        
        if encryption_enabled:
            source = EncryptionDecorator(source)
        if compression_enabled:
            source = CompressionDecorator(source)
            
        return SalaryManager(source)

# Класс  приложения
class Application:
    def run(self):
        config = ApplicationConfigurator()
        
        print(" Запуск приложения с шифрованием и сжатием : ")
        app_logger = config.configuration_example(encryption_enabled=True, compression_enabled=True)
        
        data = "Vasil: 1000, Igor: 2000"
        app_logger.save(data)
        
        print("\n Чтение данных :")
        print("\n Результат:", app_logger.load())

# Запуск (точка входа)
if __name__ == "__main__":
    app = Application()
    app.run()