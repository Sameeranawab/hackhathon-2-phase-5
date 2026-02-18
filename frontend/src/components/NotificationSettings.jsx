import React, { useState, useEffect } from 'react';
import './NotificationSettings.css';

const NotificationSettings = ({ apiUrl, authToken }) => {
  const [settings, setSettings] = useState({
    email: true,
    sms: false,
    push: true
  });
  const [loading, setLoading] = useState(false);

  // In a real app, you would fetch user's notification preferences from the backend
  useEffect(() => {
    // Mock loading of settings
    setTimeout(() => {
      setSettings({
        email: true,
        sms: false,
        push: true
      });
    }, 500);
  }, []);

  const handleChange = (channel) => {
    setSettings(prev => ({
      ...prev,
      [channel]: !prev[channel]
    }));
  };

  const saveSettings = async () => {
    setLoading(true);
    try {
      // In a real app, you would send the settings to the backend
      // const response = await fetch(`${apiUrl}/users/notifications`, {
      //   method: 'PUT',
      //   headers: {
      //     'Authorization': `Bearer ${authToken}`,
      //     'Content-Type': 'application/json',
      //   },
      //   body: JSON.stringify(settings),
      // });

      // if (response.ok) {
      //   alert('Notification settings saved successfully!');
      // } else {
      //   alert('Failed to save notification settings');
      // }
      
      // For demo purposes, just show a success message
      setTimeout(() => {
        alert('Notification settings saved successfully!');
        setLoading(false);
      }, 1000);
    } catch (err) {
      alert('Error saving settings: ' + err.message);
      setLoading(false);
    }
  };

  return (
    <div className="notification-settings">
      <h2>Notification Settings</h2>
      <div className="setting-option">
        <label>
          <input
            type="checkbox"
            checked={settings.email}
            onChange={() => handleChange('email')}
          />
          Email Notifications
        </label>
      </div>
      <div className="setting-option">
        <label>
          <input
            type="checkbox"
            checked={settings.sms}
            onChange={() => handleChange('sms')}
          />
          SMS Notifications
        </label>
      </div>
      <div className="setting-option">
        <label>
          <input
            type="checkbox"
            checked={settings.push}
            onChange={() => handleChange('push')}
          />
          Push Notifications
        </label>
      </div>
      <button 
        onClick={saveSettings} 
        disabled={loading}
        className="save-button"
      >
        {loading ? 'Saving...' : 'Save Settings'}
      </button>
    </div>
  );
};

export default NotificationSettings;