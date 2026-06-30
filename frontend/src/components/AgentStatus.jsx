function AgentStatus({ agents }) {

    return (

        <div className="agent-status">

            <h2>🤖 AI Agent Activity</h2>

            {agents.map((agent, index) => (

                <div key={index} className="agent-row">

                    <span>{agent.icon} {agent.name}</span>

                    <span>{agent.status}</span>

                </div>

            ))}

        </div>

    );

}

export default AgentStatus;