function StatusBar({ topic, currentSpeaker, debateStatus }) {

    return (

        <div className="status-bar">

            <div>

                <strong>📌 Topic</strong>

                <p>{topic}</p>

            </div>

            <div>

                <strong>🟢 Status</strong>

                <p>{debateStatus}</p>

            </div>

            <div>

                <strong>🎙 Current Speaker</strong>

                <p>{currentSpeaker}</p>

            </div>

        </div>

    );

}

export default StatusBar;