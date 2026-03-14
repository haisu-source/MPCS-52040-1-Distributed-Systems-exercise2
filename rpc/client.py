import rpyc


def main():
    conn = rpyc.connect("localhost", 12345)
    conn.root.append(2)
    conn.root.append(4)
    conn.root.append(6)
    print(conn.root.values())
    conn.close()


if __name__ == "__main__":
    main()
