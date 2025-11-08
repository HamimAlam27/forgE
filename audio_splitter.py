from pydub import AudioSegment
import os

def split_audio(input_file, output_dir='split_clips', segment_length=1000):
    """
    Split an audio file into segments of specified length.
    
    Args:
        input_file (str): Path to the input audio file
        output_dir (str): Directory to save the split clips (default: 'split_clips')
        segment_length (int): Length of each segment in milliseconds (default: 1000ms = 1s)
    """
    # Create output directory if it doesn't exist
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
    
    # Load the audio file
    try:
        audio = AudioSegment.from_file(input_file)
    except Exception as e:
        print(f"Error loading audio file: {e}")
        return
    
    # Calculate the number of segments
    duration = len(audio)
    segments = duration // segment_length
    
    # Split the audio file
    for i in range(segments):
        start_time = i * segment_length
        end_time = start_time + segment_length
        segment = audio[start_time:end_time]
        
        # Generate output filename
        output_filename = os.path.join(output_dir, f"segment_{i+1}.wav")
        
        # Export the segment
        try:
            segment.export(output_filename, format="wav")
            print(f"Created segment {i+1}/{segments}: {output_filename}")
        except Exception as e:
            print(f"Error exporting segment {i+1}: {e}")

if __name__ == "__main__":
    # Example usage
    input_file = input("Enter the path to your audio file: ")
    output_dir = input("Enter the output directory name (default: split_clips): ").strip() or "split_clips"
    
    split_audio(input_file, output_dir)
    print("\nAudio splitting complete!")