import rpyc
from rpyc.utils.server import ThreadedServer


class RPCList(rpyc.Service):
    values = []

    def exposed_append(self, data):
        self.values.append(data)
        return list(self.values)

    def exposed_values(self):
        return list(self.values)


if __name__ == "__main__":
    print("RPC server listening on 0.0.0.0:12345")
    server = ThreadedServer(RPCList, port=12345)
    server.start()
