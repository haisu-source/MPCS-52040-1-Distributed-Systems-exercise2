import zmq


def main():
    context = zmq.Context()
    socket = context.socket(zmq.REP)
    socket.bind("tcp://127.0.0.1:7777")
    print("ZMQ server listening on tcp://127.0.0.1:7777")

    while True:
        message = socket.recv_string()
        print(f"received: {message}")
        socket.send_string("pong")


if __name__ == "__main__":
    main()
