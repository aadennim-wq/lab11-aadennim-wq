# Intermediate programming practice: async and sockets.
#
# For EACH problem, work out your problem-solving OUTLINE first, then implement it (you
# may use an AI assistant to help - see the README). The async parts must actually run
# their work CONCURRENTLY (that's the whole point), not one after another.
#
# Do not rename the functions - the tests use these names.

import asyncio
import socket


async def gather_doubled(numbers):
    # Outline (write your plan here first):
    #   gather all the doubled numbers and return them as a list in the same order as before,
    # do this by appending all of the new numbers into a new list after using asyncio.gather().

    # TODO (Part 1, async): run one async task per number that returns n * 2, all
    #   CONCURRENTLY with asyncio.gather, and return the results as a list in the same
    #   order as `numbers`.
    
    
    #create an empty list
    gathered_results = []
    for n in numbers:
        # for number in numbers
        change= await asyncio.gather(*[asyncio.create_task(asyncio.sleep(0, result=n * 2))])
        #gather a task of doubling the number by 2 and add it to a gathered results list.
        gathered_results.append(change[0])
    return gathered_results




async def fastest(jobs):
    # Outline:
    #   create a task for each job that sleeps for a specific given time and return the label when done
    # and return whatever task is done first using asyncio.as_completed(tasks)
    # TODO (Part 2, async): `jobs` is a list of (label, delay) pairs. Start them all
    #   concurrently - each one just does `await asyncio.sleep(delay)` - and return the
    #   label of the FIRST job to finish. (Hint: asyncio.as_completed.)

    tasks = [asyncio.create_task(asyncio.sleep(delay, result=label)) for label, delay in jobs]
    #creates a task for each job that sleeps for the specified delay and returns the label when done
    async for task in asyncio.as_completed(tasks):
    #async for task in asyncio as completed in tasks returns whatever task finishes first
        return await task


def echo_once(host, port, message):
    # Outline:

    #   open a TCP socket and connect to (host, port), then send a message and receive the same message back
    #   and then return the decoded reply out of the function .


    # TODO (Part 3, sockets): open a TCP socket and connect to (host, port). Send
    #   `message` (encode it to bytes first), receive the server's reply, and return it
    #   as a string. (Hint: socket.socket, .connect, .sendall, .recv, .decode.)
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)#opens a socket
    sock.connect((host, port))#connects host and port
    sock.sendall(message.encode())#sends and encodes the message
    reply = sock.recv(1024)# takes in the reply
    sock.close()# closes the socket after receiving reply
    return reply.decode()#returns the decoded reply
    


def main():
    # Optional scratch space - try the async parts here, e.g.:
    print(asyncio.run(gather_doubled([1, 2, 3, 4])))   # [2, 4, 6, 8]
    pass


if __name__ == "__main__":
    main()
