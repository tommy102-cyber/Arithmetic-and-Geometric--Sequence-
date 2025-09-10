import streamlit as st

def generate_arithmetic_sequence(first_term, common_difference, num_terms):
    """
    Generate an arithmetic sequence given the first term, common difference, and number of terms.
    
    Args:
        first_term (float): The first term of the sequence
        common_difference (float): The common difference between consecutive terms
        num_terms (int): The number of terms to generate
    
    Returns:
        list: A list containing the arithmetic sequence
    """
    sequence = []
    for i in range(num_terms):
        term = first_term + (i * common_difference)
        sequence.append(term)
    return sequence

def generate_geometric_sequence(first_term, common_ratio, num_terms):
    """
    Generate a geometric sequence given the first term, common ratio, and number of terms.
    
    Args:
        first_term (float): The first term of the sequence
        common_ratio (float): The ratio between consecutive terms
        num_terms (int): The number of terms to generate
    
    Returns:
        list: A list containing the geometric sequence
    """
    sequence = []
    for i in range(num_terms):
        term = first_term * (common_ratio ** i)
        sequence.append(term)
    return sequence

def calculate_geometric_series_sum(first_term, common_ratio, num_terms):
    """
    Calculate the sum of a geometric series.
    
    Args:
        first_term (float): The first term of the sequence
        common_ratio (float): The ratio between consecutive terms
        num_terms (int): The number of terms
    
    Returns:
        float: The sum of the geometric series
    """
    if common_ratio == 1:
        return first_term * num_terms
    else:
        return first_term * (1 - common_ratio ** num_terms) / (1 - common_ratio)

def validate_inputs(first_term, common_difference, num_terms):
    """
    Validate the input parameters for the arithmetic sequence.
    
    Args:
        first_term (str): First term input as string
        common_difference (str): Common difference input as string
        num_terms (str): Number of terms input as string
    
    Returns:
        tuple: (is_valid, error_message, parsed_values)
    """
    try:
        # Parse first term
        first_term_val = float(first_term) if first_term else 0.0
        
        # Parse common difference
        common_diff_val = float(common_difference) if common_difference else 0.0
        
        # Parse number of terms
        num_terms_val = int(num_terms) if num_terms else 0
        
        # Validate number of terms
        if num_terms_val <= 0:
            return False, "Number of terms must be a positive integer greater than 0.", None
        
        if num_terms_val > 1000:
            return False, "Number of terms cannot exceed 1000 for performance reasons.", None
        
        return True, "", (first_term_val, common_diff_val, num_terms_val)
        
    except ValueError as e:
        if "invalid literal" in str(e).lower():
            if "int()" in str(e):
                return False, "Number of terms must be a valid integer.", None
            else:
                return False, "First term and common difference must be valid numbers.", None
        return False, f"Invalid input: {str(e)}", None

def validate_geometric_inputs(first_term, common_ratio, num_terms):
    """
    Validate the input parameters for the geometric sequence.
    
    Args:
        first_term (str): First term input as string
        common_ratio (str): Common ratio input as string
        num_terms (str): Number of terms input as string
    
    Returns:
        tuple: (is_valid, error_message, parsed_values)
    """
    try:
        # Parse first term
        first_term_val = float(first_term) if first_term else 1.0
        
        # Parse common ratio
        common_ratio_val = float(common_ratio) if common_ratio else 1.0
        
        # Parse number of terms
        num_terms_val = int(num_terms) if num_terms else 0
        
        # Validate number of terms
        if num_terms_val <= 0:
            return False, "Number of terms must be a positive integer greater than 0.", None
        
        if num_terms_val > 1000:
            return False, "Number of terms cannot exceed 1000 for performance reasons.", None
        
        # Additional validation for geometric sequences
        if first_term_val == 0:
            return False, "First term cannot be zero for a geometric sequence.", None
        
        return True, "", (first_term_val, common_ratio_val, num_terms_val)
        
    except ValueError as e:
        if "invalid literal" in str(e).lower():
            if "int()" in str(e):
                return False, "Number of terms must be a valid integer.", None
            else:
                return False, "First term and common ratio must be valid numbers.", None
        return False, f"Invalid input: {str(e)}", None

def main():
    """Main function to run the Streamlit app."""
    
    # App title and description
    st.title("🔢 Sequence Generator")
    st.markdown("""
    This app generates arithmetic and geometric sequences based on your input parameters.
    Choose your sequence type and input the parameters to generate the sequence and calculate its properties.
    """)
    
    # Sequence type selection
    st.header("🎯 Sequence Type")
    sequence_type = st.radio(
        "Choose the type of sequence to generate:",
        options=["Arithmetic", "Geometric"],
        index=0,
        horizontal=True,
        help="Arithmetic: constant difference between terms | Geometric: constant ratio between terms"
    )
    
    # Create input section
    st.header("📝 Input Parameters")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        first_term = st.text_input(
            "First Term (a₁)",
            value="1",
            help="The first number in the sequence"
        )
    
    with col2:
        if sequence_type == "Arithmetic":
            common_difference = st.text_input(
                "Common Difference (d)",
                value="2",
                help="The constant value added to each term to get the next term"
            )
            common_ratio = ""  # Initialize for LSP
        else:  # Geometric
            common_ratio = st.text_input(
                "Common Ratio (r)",
                value="2",
                help="The constant value multiplied to each term to get the next term"
            )
            common_difference = ""  # Initialize for LSP
    
    with col3:
        num_terms = st.text_input(
            "Number of Terms (n)",
            value="10",
            help="How many terms to generate (max: 1000)"
        )
    
    # Generate sequence button
    if st.button("🚀 Generate Sequence", type="primary"):
        # Initialize variables
        sequence = None
        first_term_val = None
        num_terms_val = None
        common_diff_val = None
        common_ratio_val = None
        
        if sequence_type == "Arithmetic":
            # Validate inputs for arithmetic sequence
            is_valid, error_message, parsed_values = validate_inputs(first_term, common_difference, num_terms)
            
            if not is_valid:
                st.error(f"❌ {error_message}")
            else:
                if parsed_values is not None:
                    first_term_val, common_diff_val, num_terms_val = parsed_values
                
                # Generate the arithmetic sequence
                try:
                    sequence = generate_arithmetic_sequence(first_term_val, common_diff_val, num_terms_val)
                    
                    # Display results
                    st.header("📊 Generated Arithmetic Sequence")
                    
                    # Show sequence formula
                    st.subheader("Formula")
                    st.latex(f"a_n = {first_term_val} + (n-1) \\times {common_diff_val}")
                    
                    # Display sequence information
                    col1, col2, col3 = st.columns(3)
                    with col1:
                        st.metric("First Term", first_term_val)
                    with col2:
                        st.metric("Common Difference", common_diff_val)
                    with col3:
                        st.metric("Number of Terms", num_terms_val)
                        
                except Exception as e:
                    st.error(f"❌ An error occurred while generating the sequence: {str(e)}")
        
        else:  # Geometric sequence
            # Validate inputs for geometric sequence
            is_valid, error_message, parsed_values = validate_geometric_inputs(first_term, common_ratio, num_terms)
            
            if not is_valid:
                st.error(f"❌ {error_message}")
            else:
                if parsed_values is not None:
                    first_term_val, common_ratio_val, num_terms_val = parsed_values
                
                # Generate the geometric sequence
                try:
                    sequence = generate_geometric_sequence(first_term_val, common_ratio_val, num_terms_val)
                    series_sum = calculate_geometric_series_sum(first_term_val, common_ratio_val, num_terms_val)
                    
                    # Display results
                    st.header("📊 Generated Geometric Sequence")
                    
                    # Show sequence formula
                    st.subheader("Formula")
                    st.latex(f"a_n = {first_term_val} \\times {common_ratio_val}^{{n-1}}")
                    
                    # Display sequence information
                    col1, col2, col3, col4 = st.columns(4)
                    with col1:
                        st.metric("First Term", first_term_val)
                    with col2:
                        st.metric("Common Ratio", common_ratio_val)
                    with col3:
                        st.metric("Number of Terms", num_terms_val)
                    with col4:
                        st.metric("Series Sum", round(series_sum, 2))
                        
                except Exception as e:
                    st.error(f"❌ An error occurred while generating the sequence: {str(e)}")
        
        # Common display logic for both sequence types
        if sequence is not None:
            try:
                
                # Display the sequence
                st.subheader("Sequence")
                
                # Format sequence for display
                if len(sequence) <= 20:
                    # Show all terms for small sequences
                    sequence_str = ", ".join([str(term) for term in sequence])
                    st.write(f"**{sequence_str}**")
                else:
                    # Show first 10 and last 10 terms for large sequences
                    first_10 = ", ".join([str(term) for term in sequence[:10]])
                    last_10 = ", ".join([str(term) for term in sequence[-10:]])
                    st.write(f"**{first_10}** ... **{last_10}**")
                    st.info(f"Showing first 10 and last 10 terms of {num_terms_val} total terms.")
                
                # Show additional information
                st.subheader("📈 Sequence Analysis")
                col1, col2 = st.columns(2)
                
                with col1:
                    st.metric("Sum of Sequence", sum(sequence))
                    st.metric("Minimum Value", min(sequence))
                
                with col2:
                    st.metric("Average Value", round(sum(sequence) / len(sequence), 2))
                    st.metric("Maximum Value", max(sequence))
                
                # Option to download as text
                sequence_text = "\n".join([f"Term {i+1}: {term}" for i, term in enumerate(sequence)])
                if sequence_type == "Arithmetic":
                    filename = f"arithmetic_sequence_{first_term_val}_{common_diff_val}_{num_terms_val}.txt"
                else:
                    filename = f"geometric_sequence_{first_term_val}_{common_ratio_val}_{num_terms_val}.txt"
                
                st.download_button(
                    label="📥 Download Sequence as Text",
                    data=sequence_text,
                    file_name=filename,
                    mime="text/plain"
                )
                
            except Exception as e:
                st.error(f"❌ An error occurred while displaying the sequence: {str(e)}")
    
    # Add information section
    st.markdown("---")
    st.header("ℹ️ About Sequences")
    
    col1, col2 = st.columns(2)
    
    with col1:
        with st.expander("📈 Arithmetic Sequences"):
            st.markdown("""
            **What is an Arithmetic Sequence?**
            
            An arithmetic sequence is a sequence where the difference between consecutive terms is constant. This difference is called the "common difference".
            
            **Formula:**
            - General term: aₙ = a₁ + (n-1) × d
            - Sum of n terms: Sₙ = n/2 × [2a₁ + (n-1) × d]
            
            **Where:**
            - aₙ = nth term
            - a₁ = first term
            - d = common difference
            - n = number of terms
            
            **Examples:**
            - 1, 3, 5, 7, 9... (first term = 1, common difference = 2)
            - 10, 7, 4, 1, -2... (first term = 10, common difference = -3)
            """)
    
    with col2:
        with st.expander("📊 Geometric Sequences"):
            st.markdown("""
            **What is a Geometric Sequence?**
            
            A geometric sequence is a sequence where each term after the first is found by multiplying the previous term by a constant value called the "common ratio".
            
            **Formula:**
            - General term: aₙ = a₁ × r^(n-1)
            - Sum of n terms: Sₙ = a₁ × (1 - r^n) / (1 - r) for r ≠ 1
            - Sum of n terms: Sₙ = n × a₁ for r = 1
            
            **Where:**
            - aₙ = nth term
            - a₁ = first term
            - r = common ratio
            - n = number of terms
            
            **Examples:**
            - 2, 4, 8, 16, 32... (first term = 2, common ratio = 2)
            - 1, 0.5, 0.25, 0.125... (first term = 1, common ratio = 0.5)
            """)

if __name__ == "__main__":
    main()
