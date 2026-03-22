const { useState, useEffect, useRef } = React;

function App() {
    const [messages, setMessages] = useState([
        { type: "bot", text: "Hello! I am your Business Data Assistant. Ask me anything about orders, deliveries, invoices, or payments.", sql: null, time: null }
    ]);
    const [input, setInput] = useState("");
    const [loading, setLoading] = useState(false);
    const [graphData, setGraphData] = useState({ nodes: [], links: [] });
    
    // Automatically scroll to bottom of messages
    const messagesEndRef = useRef(null);
    useEffect(() => {
        messagesEndRef.current?.scrollIntoView({ behavior: "smooth" });
    }, [messages]);

    useEffect(() => {
        // Load initial graph data
        fetch("http://localhost:8000/graph")
            .then(res => res.json())
            .then(data => setGraphData(data))
            .catch(err => console.error("Error loading graph:", err));
    }, []);

    const sendQuery = async () => {
        if (!input.trim()) return;
        
        const q = input.trim();
        setInput("");
        setMessages(prev => [...prev, { type: "user", text: q }]);
        setLoading(true);

        try {
            const res = await fetch("http://localhost:8000/query", {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify({ question: q })
            });
            const data = await res.json();
            
            setMessages(prev => [...prev, { 
                type: "bot", 
                text: data.answer, 
                sql: data.sql,
                time: data.execution_time
            }]);
        } catch (error) {
            setMessages(prev => [...prev, { type: "bot", text: "Error connecting to server. Is the backend running?" }]);
        } finally {
            setLoading(false);
        }
    };

    return (
        <div className="container">
            <div className="chat-panel">
                <div className="messages">
                    {messages.map((m, idx) => (
                        <div key={idx} className={`msg ${m.type}`}>
                            <div>{m.text}</div>
                            {m.sql && (
                                <details style={{ marginTop: '10px' }}>
                                    <summary style={{ cursor: 'pointer', fontSize: '0.85rem', color: '#94a3b8' }}>Show SQL</summary>
                                    <pre>{m.sql}</pre>
                                </details>
                            )}
                            {m.time > 0 && (
                                <div className="meta-info">Execution Time: {m.time}s</div>
                            )}
                        </div>
                    ))}
                    {loading && <div className="loading">Assistant is thinking...</div>}
                    <div ref={messagesEndRef} />
                </div>
                
                <div className="input-area">
                    <input 
                        value={input} 
                        onChange={e => setInput(e.target.value)}
                        onKeyDown={e => e.key === 'Enter' && sendQuery()}
                        placeholder="e.g., Which orders are not billed?" 
                        disabled={loading}
                    />
                    <button onClick={sendQuery} disabled={loading || !input.trim()}>
                        Send
                    </button>
                </div>
            </div>

            <div className="graph-panel">
                {graphData.nodes.length > 0 && (
                    <ForceGraph2D
                        graphData={graphData}
                        nodeLabel="id"
                        nodeAutoColorBy="group"
                        width={window.innerWidth * 0.55} // roughly 55% of screen width
                        height={window.innerHeight - 70} // subtract header height
                        linkDirectionalArrowLength={3.5}
                        linkDirectionalArrowRelPos={1}
                        backgroundColor="#060913"
                    />
                )}
            </div>
        </div>
    );
}

const root = ReactDOM.createRoot(document.getElementById('root'));
root.render(<App />);
