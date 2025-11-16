class LogNode:
    def __init__(self, data):
        self.data = data
        self.next = None

class LogStream:
    def __init__(self):
        self.head = None
        self.tail = None

    def add_log(self, log_data):
        new_node = LogNode(log_data)
        if not self.head:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node

    def view_logs(self):
        current = self.head
        if not current:
            print("No logs available.")
            return
        while current:
            print(current.data, end=" -> ")
            current = current.next
        print("None")

log_stream = LogStream()
log_stream.add_log("Device started")
log_stream.add_log("Device connected to network")
log_stream.add_log("Data received")
log_stream.view_logs()

