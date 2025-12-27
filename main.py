
import streamlit as st
import math

# Page configuration
st.set_page_config(
    page_title="Free Fall Calculator",
    page_icon="📐",
    layout="wide"
)

# Title and description
st.title("Free Fall Motion Calculator")
st.markdown("### Analyze falling objects using: **s = 490t²**")
st.markdown("*where s = distance (cm) and t = time (seconds)*")
st.divider()

# Create two columns for input and results
col1, col2 = st.columns(2)

with col1:
    st.header("Input Parameters")
    
    # Distance input
    distance = st.number_input(
        "Distance Fallen (cm)",
        min_value=0.01,
        value=160.0,
        step=1.0,
        help="Enter the distance the object has fallen in centimeters"
    )
    
    # Flash interval input (optional)
    flash_interval = st.number_input(
        "Flash Time Interval (seconds) - Optional",
        min_value=0.0,
        value=0.0,
        step=0.01,
        help="Time between flashes in the photograph"
    )
    
    # Calculate button
    calculate_button = st.button("Calculate", type="primary", use_container_width=True)
    
    # Show formulas
    st.info("""
    **Key Formulas:**
    - Position: s = 490t²
    - Velocity: v = 980t
    - Acceleration: a = 980 cm/s²
    - Average velocity: v_avg = s/t
    """)

with col2:
    st.header("Results")
    
    if calculate_button:
        # PART A: Calculate time and average velocity
        # Using the formula s = 490t², we solve for t
        # t = square root of (s / 490)
        time = math.sqrt(distance / 490)
        
        # Average velocity = total distance / total time
        avg_velocity = distance / time
        
        # PART B: Calculate instantaneous velocity and acceleration
        # Instantaneous velocity at time t: v = 980t
        inst_velocity = 980 * time
        
        # Acceleration is constant in free fall
        acceleration = 980
        
        # Display Part A results
        st.subheader("Part (a): Time & Average Velocity")
        st.success(f"**Distance fallen:** {distance:.2f} cm")
        st.success(f"**Time to fall:** {time:.4f} seconds")
        st.success(f"**Average velocity:** {avg_velocity:.2f} cm/s")
        
        st.divider()
        
        # Display Part B results
        st.subheader("Part (b): Instantaneous Values")
        st.info(f"**Velocity at {distance:.0f} cm:** {inst_velocity:.2f} cm/s")
        st.info(f"**Acceleration (constant):** {acceleration} cm/s²")
        
        # PART C: Calculate flashing rate (if provided)
        if flash_interval > 0:
            st.divider()
            st.subheader("Part (c): Flashing Rate")
            
            # Flashing rate = 1 / time interval
            flash_rate = 1 / flash_interval
            
            st.warning(f"**Flash interval:** {flash_interval} seconds")
            st.warning(f"**Flashing rate:** {flash_rate:.2f} Hz")
            st.warning(f"**Flashes per second:** {flash_rate:.2f} flashes/s")
        
        # Additional interpretation
        st.divider()
        st.subheader("Interpretation")
        st.markdown(f"""
        - The ball accelerates continuously as it falls
        - Average velocity ({avg_velocity:.2f} cm/s) < Instantaneous velocity ({inst_velocity:.2f} cm/s)
        - The ratio v_inst/v_avg = {inst_velocity/avg_velocity:.2f}, confirming uniform acceleration
        """)
    else:
        st.info("Enter parameters and click **Calculate** to see results")

# Footer with explanation
st.divider()
st.markdown("""
**How it works:**
1. You input the distance the ball has fallen
2. The program calculates how long it took to fall that distance
3. It then calculates the average speed and the exact speed at that moment
4. Optionally, it can calculate how many times per second the camera flashed

**Perfect for analyzing multiflash photographs of falling objects**
""")

# Sidebar with additional information
with st.sidebar:
    st.header("Help & Information")
    
    st.markdown("### How to use:")
    st.markdown("""
    1. Enter the distance in centimeters
    2. (Optional) Enter flash time interval
    3. Click the Calculate button
    4. View your results
    """)
    
    st.markdown("### Example:")
    st.markdown("""
    If a ball falls **160 cm**:
    - Time ≈ 0.57 seconds
    - Average velocity ≈ 280 cm/s
    - Instantaneous velocity ≈ 560 cm/s
    """)
    
    st.markdown("### Understanding the results:")
    st.markdown("""
    - **Time**: How long it took to fall
    - **Average velocity**: Total distance ÷ time
    - **Instantaneous velocity**: Speed at exact moment
    - **Acceleration**: Rate of speed increase (constant = 980 cm/s²)
    """)
