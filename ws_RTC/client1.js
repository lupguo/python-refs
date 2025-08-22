// client1.js (模拟用户 A)
const userId = "userA";
const targetUserId = "userB"; // 假设要呼叫 userB
const ws = new WebSocket("ws://localhost:8765");
let peerConnection; // RTCPeerConnection 对象，实际 WebRTC 会用到

ws.onopen = () => {
    console.log(`${userId} connected to signaling server.`);
    // 注册自己
    ws.send(JSON.stringify({type: "register", userId: userId}));
};

ws.onmessage = async (event) => {
    const message = JSON.parse(event.data);
    console.log(`${userId} received message:`, message);

    switch (message.type) {
        case "offer":
            // 收到对方的 SDP Offer，设置远程描述并创建 Answer
            // await peerConnection.setRemoteDescription(new RTCSessionDescription(message.sdp));
            // const answer = await peerConnection.createAnswer();
            // await peerConnection.setLocalDescription(answer);
            // ws.send(JSON.stringify({ type: "answer", sdp: answer.sdp, targetUserId: message.senderId }));
            console.log(`[${userId}] Received Offer from ${message.senderId}. (Simulated)`);
            // 模拟发送 Answer
            setTimeout(() => {
                ws.send(JSON.stringify({type: "answer", sdp: "simulated_answer_sdp", targetUserId: message.senderId}));
                console.log(`[${userId}] Sent Simulated Answer to ${message.senderId}.`);
            }, 1000);
            break;
        case "answer":
            // 收到对方的 SDP Answer，设置远程描述
            // await peerConnection.setRemoteDescription(new RTCSessionDescription(message.sdp));
            console.log(`[${userId}] Received Answer from ${message.senderId}. (Simulated)`);
            break;
        case "candidate":
            // 收到对方的 ICE Candidate，添加到 PeerConnection
            // await peerConnection.addIceCandidate(new RTCIceCandidate(message.candidate));
            console.log(`[${userId}] Received ICE Candidate from ${message.senderId}. (Simulated)`);
            break;
        case "error":
            console.error(`[${userId}] Server error: ${message.message}`);
            break;
        // 其他信令类型，如 call, hangup 等
    }
};

ws.onclose = () => {
    console.log(`${userId} disconnected from signaling server.`);
};

ws.onerror = (error) => {
    console.error(`${userId} WebSocket error:`, error);
};

// 模拟发起呼叫 (userA 呼叫 userB)
function initiateCall() {
    // 实际 WebRTC 中，这里会创建 RTCPeerConnection，获取本地媒体流，创建 Offer
    // const offer = await peerConnection.createOffer();
    // await peerConnection.setLocalDescription(offer);
    // ws.send(JSON.stringify({ type: "offer", sdp: offer.sdp, targetUserId: targetUserId }));
    console.log(`[${userId}] Initiating call to ${targetUserId}... (Simulated)`);
    ws.send(JSON.stringify({type: "offer", sdp: "simulated_offer_sdp", targetUserId: targetUserId}));

    // 模拟发送 ICE Candidate
    setTimeout(() => {
        ws.send(JSON.stringify({
            type: "candidate",
            candidate: "simulated_ice_candidate_1",
            targetUserId: targetUserId
        }));
        ws.send(JSON.stringify({
            type: "candidate",
            candidate: "simulated_ice_candidate_2",
            targetUserId: targetUserId
        }));
        console.log(`[${userId}] Sent Simulated ICE Candidates to ${targetUserId}.`);
    }, 2000);
}

// 稍后发起呼叫，确保连接已建立
setTimeout(initiateCall, 2000);
