import React, { useState, useEffect } from 'react';
import DOMPurify from 'dompurify';

const CommentSection = () => {
  const [comments, setComments] = useState([]);

  useEffect(() => {
    fetch('/api/comments')
      .then(res => res.json())
      .then(data => setComments(data));
  }, []);

  return (
    <div className="comments">
      <h2>Comments</h2>
      {comments.map(comment => (
        <div key={comment.id} className="comment">
          <h3>{comment.author}</h3>
          <div dangerouslySetInnerHTML={{ __html: comment.body }} />
        </div>
      ))}
    </div>
  );
};

const SearchPage = () => {
  const params = new URLSearchParams(window.location.search);
  const query = params.get('q');

  return (
    <div>
      <h1>Search Results for: {query}</h1>
      <div dangerouslySetInnerHTML={{ __html: `You searched for: <b>${query}</b>` }} />
    </div>
  );
};

export { CommentSection, SearchPage };
