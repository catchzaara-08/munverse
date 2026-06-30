function Moderator({ message, stage }) {

    return (

        <div className="moderator-panel">

            <h2>🎙 Moderator</h2>

            <p><strong>Stage:</strong> {stage}</p>

            <div className="moderator-message">

                {message}

            </div>

        </div>

    );

}

export default Moderator;