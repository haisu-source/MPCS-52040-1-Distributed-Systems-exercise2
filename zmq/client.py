import zmq


def main():
    context = zmq.Context()
    socket = context.socket(zmq.REQ)
    socket.connect("tcp://127.0.0.1:7777")
    socket.send_string("ping")
    print(socket.recv_string())


if __name__ == "__main__":
    main()
