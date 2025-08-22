// client2.js (模拟用户 B)
const userId = "userB";
const ws = new WebSocket("ws://localhost:8765");
let peerConnection; // RTCPeerConnection 对象，实际 WebRTC 会用到

ws.onopen = () => {
    console.log(`${userId} connected to signaling server.`);
    ws.send(JSON.stringify({type: "register", userId: userId}));
};

ws.onmessage = async (event) => {
    const message = JSON.parse(event.data);
    console.log(`${userId} received message:`, message);

    switch (message.type) {
        case "offer":
            console.log(`[${userId}] Received Offer from ${message.senderId}. (Simulated)`);
            // 模拟发送 Answer
            setTimeout(() => {
                ws.send(JSON.stringify({type: "answer", sdp: "simulated_answer_sdp", targetUserId: message.senderId}));
                console.log(`[${userId}] Sent Simulated Answer to ${message.senderId}.`);
            }, 1000);
            break;
        case "answer":
            console.log(`[${userId}] Received Answer from ${message.senderId}. (Simulated)`);
            break;
        case "candidate":
            console.log(`[${userId}] Received ICE Candidate from ${message.senderId}. (Simulated)`);
            break;
        case "error":
            console.error(`[${userId}] Server error: ${message.message}`);
            break;
    }
};

ws.onclose = () => {
    console.log(`${userId} disconnected from signaling server.`);
};

ws.onerror = (error) => {
    console.error(`${userId} WebSocket error:`, error);
};
