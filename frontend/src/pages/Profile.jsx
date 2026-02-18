import React from 'react';
import NotificationSettings from '../components/NotificationSettings';
import './Profile.css';

const Profile = ({ apiUrl, authToken }) => {
  return (
    <div className="profile-page">
      <header className="profile-header">
        <h1>User Profile</h1>
      </header>

      <main className="profile-content">
        <section className="account-info">
          <h2>Account Information</h2>
          <div className="info-item">
            <label>Email:</label>
            <span>user@example.com</span>
          </div>
          <div className="info-item">
            <label>Member since:</label>
            <span>January 1, 2024</span>
          </div>
        </section>

        <section className="notification-settings-section">
          <NotificationSettings apiUrl={apiUrl} authToken={authToken} />
        </section>

        <section className="security-settings">
          <h2>Security Settings</h2>
          <div className="setting-option">
            <button>Change Password</button>
          </div>
          <div className="setting-option">
            <button>Manage 2FA</button>
          </div>
        </section>
      </main>
    </div>
  );
};

export default Profile;