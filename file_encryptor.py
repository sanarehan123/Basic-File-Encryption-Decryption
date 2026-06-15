import streamlit as st
from pathlib import Path
from cryptography.fernet import Fernet
import os

# Page config
st.set_page_config(
    page_title="File Encryptor",
    page_icon="🔐",
    layout="centered",
    initial_sidebar_state="collapsed"
)

st.title("🔐 File Encryptor")
st.markdown("**Secure • Simple • Private**")

# Key Management
def load_or_generate_key():
    key_file = "secret.key"
    if os.path.exists(key_file):
        with open(key_file, "rb") as f:
            return f.read()
    else:
        key = Fernet.generate_key()
        with open(key_file, "wb") as f:
            f.write(key)
        st.success(f"✅ New encryption key generated and saved as `{key_file}`")
        return key

key = load_or_generate_key()
fernet = Fernet(key)

# Tabs
tab1, tab2 = st.tabs(["🔒 Encrypt File", "🔓 Decrypt File"])

with tab1:
    st.subheader("Encrypt a File")
    uploaded_file = st.file_uploader("Choose a file to encrypt", type=None, key="encrypt")
    
    if uploaded_file:
        st.info(f"📄 **File selected:** {uploaded_file.name} ({uploaded_file.size/1024/1024:.2f} MB)")
        
        if st.button("🔐 Encrypt File", type="primary", use_container_width=True):
            try:
                data = uploaded_file.read()
                encrypted = fernet.encrypt(data)
                
                output_name = uploaded_file.name.rsplit('.', 1)
                if len(output_name) > 1:
                    encrypted_name = f"{output_name[0]}_encrypted.{output_name[1]}"
                else:
                    encrypted_name = f"{uploaded_file.name}_encrypted"
                
                st.success("✅ **Encryption Successful!**")
                st.download_button(
                    label="⬇️ Download Encrypted File",
                    data=encrypted,
                    file_name=encrypted_name,
                    mime="application/octet-stream",
                    use_container_width=True
                )
            except Exception as e:
                st.error(f"❌ Encryption failed: {e}")

with tab2:
    st.subheader("Decrypt a File")
    uploaded_file_dec = st.file_uploader("Choose an encrypted file to decrypt", type=None, key="decrypt")
    
    if uploaded_file_dec:
        st.info(f"📄 **File selected:** {uploaded_file_dec.name}")
        
        if st.button("🔓 Decrypt File", type="primary", use_container_width=True):
            try:
                data = uploaded_file_dec.read()
                decrypted = fernet.decrypt(data)
                
                output_name = uploaded_file_dec.name.replace("_encrypted", "")
                if output_name == uploaded_file_dec.name:
                    name_parts = uploaded_file_dec.name.rsplit('.', 1)
                    if len(name_parts) > 1:
                        output_name = f"{name_parts[0]}_decrypted.{name_parts[1]}"
                    else:
                        output_name = f"{uploaded_file_dec.name}_decrypted"
                
                st.success("✅ **Decryption Successful!**")
                st.download_button(
                    label="⬇️ Download Decrypted File",
                    data=decrypted,
                    file_name=output_name,
                    mime="application/octet-stream",
                    use_container_width=True
                )
            except Exception as e:
                st.error("❌ Decryption failed. Make sure you're using the correct key and file.")

# Sidebar Info
with st.sidebar:
    st.markdown("### About")
    st.info(
        "This tool uses **Fernet (AES-128)** symmetric encryption.\n\n"
        "All processing happens locally in your browser."
    )
    if st.button("🔑 Generate New Key"):
        key = Fernet.generate_key()
        with open("secret.key", "wb") as f:
            f.write(key)
        st.success("New key generated!")
        st.rerun()

st.caption("Made with ❤️ using Streamlit • Mobile friendly")





    